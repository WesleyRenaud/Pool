CC = clang # set compiler
CFLAGS = -std=c99 -Wall -pedantic # set flags
LIBS = -lm # set used libraries

all: libphylib.so _phylib.so

clean:
	rm -f *.o *.so phylib_wrap.c phylib.db *.svg *.html

phylib.o: phylib.c phylib.h
	$(CC) $(CFLAGS) -c phylib.c -fPIC -o phylib.o

libphylib.so: phylib.o
	$(CC) phylib.o -shared -o libphylib.so $(LIBS)

phylib_wrap.c phylib.py:
	swig -python phylib.i
	
phylib_wrap.o: phylib_wrap.c
	$(CC) $(CFLAGS) -c phylib_wrap.c -I/Library/Frameworks/Python.framework/Versions/3.11/include/python3.11 -fPIC -o phylib_wrap.o

_phylib.so: phylib_wrap.o
	$(CC) $(CFLAGS) -shared phylib_wrap.o -L. -L/Library/Frameworks/Python.framework/Versions/3.11/lib -lpython3.11 -lphylib -o _phylib.so