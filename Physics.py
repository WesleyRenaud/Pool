import math
import os
import sqlite3

import phylib

# for the entire HTML page, only needed once
FIRST_HEADER =   """<HTML>
                    <HEAD>
                        <TITLE> 8Ball </TITLE>
                        <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.6.3/jquery.min.js" > </script>
                        <script src="myscript.js" /></script>
                    </HEAD>
                        <div id="table" style="text-align: center; margin-left: auto; margin-right: auto; font-family: verdana" >
                            <p> %s </p> 
                            <svg width="270" height="540" viewBox="-25 -25 1400 2750"
                                preserveAspectRatio="xMidYMin"
                                xmlns="http://www.w3.org/2000/svg"
                                xmlns:xlink="http://www.w3.org/1999/xlink"
                                class="center">
                                <rect width="2350" height="3700" x="-500" y="-350" fill="WHITE" />
                                <rect width="1350" height="2700" x="0" y="0" fill="#C0D0C0" />"""
FIRST_FOOTER =  """             <rect width="1400" height="100" x="-25" y="2725" fill="#WHITE" />
                            </svg>      
                        </div>
                    </HTML>"""

# for only the div tag with the svg tags, used every other time
HEADER       =   """<div id="table" style="text-align: center; margin-left: auto; margin-right: auto; font-family: verdana" >
                        <p> %s </p> 
                        <svg width="270" height="540" viewBox="-25 -25 1400 2750"
                            preserveAspectRatio="xMidYMin"
                            xmlns="http://www.w3.org/2000/svg"
                            xmlns:xlink="http://www.w3.org/1999/xlink"
                            class="center">
                            <rect width="2350" height="3700" x="-500" y="-350" fill="WHITE" />
                            <rect width="1350" height="2700" x="0" y="0" fill="#C0D0C0" />"""
FOOTER       =   """        <rect width="1400" height="100" x="-25" y="2725" fill="WHITE" />
                        </svg>
                    </div>"""


################################################################################
# import constants from phylib to global varaibles
BALL_RADIUS = phylib.PHYLIB_BALL_RADIUS
BALL_DIAMETER = phylib.PHYLIB_BALL_DIAMETER

HOLE_RADIUS = phylib.PHYLIB_HOLE_RADIUS
TABLE_LENGTH = phylib.PHYLIB_TABLE_LENGTH
TABLE_WIDTH = phylib.PHYLIB_TABLE_WIDTH

SIM_RATE = phylib.PHYLIB_SIM_RATE
VEL_EPSILON = phylib.PHYLIB_VEL_EPSILON

DRAG = phylib.PHYLIB_DRAG
MAX_TIME = phylib.PHYLIB_MAX_TIME

MAX_OBJECTS = phylib.PHYLIB_MAX_OBJECTS

FRAME_INTERVAL = 0.01


################################################################################
# the standard colours of pool balls
# if you are curious check this out:  
# https://billiards.colostate.edu/faq/ball/colors/

BALL_COLOURS = [ 
    "WHITE",
    "YELLOW",
    "BLUE",
    "RED",
    "PURPLE",
    "ORANGE",
    "GREEN",
    "BROWN",
    "BLACK",
    "LIGHTYELLOW",
    "LIGHTBLUE",
    "PINK",             # no LIGHTRED
    "MEDIUMPURPLE",     # no LIGHTPURPLE
    "LIGHTSALMON",      # no LIGHTORANGE
    "LIGHTGREEN",
    "SANDYBROWN",       # no LIGHTBROWN 
    ]


################################################################################
class Coordinate( phylib.phylib_coord ):
    """
    This creates a Coordinate subclass, that adds nothing new, but looks
    more like a nice Python class.
    """
    pass


################################################################################
class StillBall( phylib.phylib_object ):
    """
    Python StillBall class.
    """

    def __init__( self, number, pos ):
        """
        Constructor function. Requires ball number and position (x,y) as
        arguments.
        """

        # this creates a generic phylib_object
        phylib.phylib_object.__init__( self, 
                                       phylib.PHYLIB_STILL_BALL, 
                                       number, 
                                       pos, None, None, 
                                       0.0, 0.0 )
      
        # this converts the phylib_object into a StillBall class
        self.__class__ = StillBall

    # add an svg method here

    def svg( self ):
        y_offset = 10
        if self.obj.still_ball.number < 10:
            x_offset = -8
        else:
            x_offset = -20

        if self.obj.still_ball.number == 0:
            # add the event handler for the cue ball
            return """ <circle cx="%d" cy="%d" r="%d" fill="%s" id="cue_ball"  onmousedown="mousedown( self )"/>\n """ % \
                                                                          ( self.obj.still_ball.pos.x, self.obj.still_ball.pos.y, \
                                                                            BALL_RADIUS, BALL_COLOURS[self.obj.still_ball.number] )

        return """ <circle cx="%d" cy="%d" r="%d" fill="%s" />\n
                        <circle cx="%d" cy="%d" r="%d" fill="WHITE" />
                            <text x="%d" y="%d" fill="BLACK" font-size="30"> %s </text>""" % \
                                                                          ( self.obj.still_ball.pos.x, self.obj.still_ball.pos.y, \
                                                                            BALL_RADIUS, BALL_COLOURS[self.obj.still_ball.number], \
                                                                            self.obj.still_ball.pos.x, self.obj.still_ball.pos.y, \
                                                                            BALL_RADIUS - 10, \
                                                                            self.obj.still_ball.pos.x + x_offset, \
                                                                            self.obj.still_ball.pos.y + y_offset, \
                                                                            str( self.obj.still_ball.number ) )


################################################################################
        
class RollingBall( phylib.phylib_object ):

    def __init__( self, number, pos, vel, acc ):
        phylib.phylib_object.__init__( self,
                                       phylib.PHYLIB_ROLLING_BALL,
                                       number,
                                       pos,
                                       vel,
                                       acc,
                                       0.0, 0.0)
        
        self.__class__ = RollingBall

    def svg( self ):
        y_offset = 10
        if self.obj.still_ball.number < 10:
            x_offset = -8
        else:
            x_offset = -20

        if self.obj.still_ball.number == 0:
            # add the event handler for the cue ball
            return """ <circle cx="%d" cy="%d" r="%d" fill="%s" id="cue_ball"  onmousedown="mousedown( self )"/>\n """ % \
                                                                          ( self.obj.rolling_ball.pos.x, self.obj.rolling_ball.pos.y, \
                                                                            BALL_RADIUS, BALL_COLOURS[self.obj.rolling_ball.number] )

        return """ <circle cx="%d" cy="%d" r="%d" fill="%s" />\n
                        <circle cx="%d" cy="%d" r="%d" fill="WHITE" />
                            <text x="%d" y="%d" fill="BLACK" font-size="30"> %s </text>""" % \
                                                                          ( self.obj.rolling_ball.pos.x, self.obj.rolling_ball.pos.y, \
                                                                            BALL_RADIUS, BALL_COLOURS[self.obj.rolling_ball.number], \
                                                                            self.obj.still_ball.pos.x, self.obj.still_ball.pos.y, \
                                                                            BALL_RADIUS - 10, \
                                                                            self.obj.rolling_ball.pos.x + x_offset, \
                                                                            self.obj.rolling_ball.pos.y + y_offset, \
                                                                            str( self.obj.rolling_ball.number ) )

        
################################################################################
        
class Hole( phylib.phylib_object ):

    def __init__( self, pos ):
        phylib.phylib_object.__init__( self,
                                       phylib.PHYLIB_HOLE,
                                       0,
                                       pos, None, None,
                                       0.0, 0.0)
        
        self.__class__ = Hole

    def svg( self ):
        return """ <circle cx="%d" cy="%d" r="%d" fill="black" />\n""" % (self.obj.hole.pos.x, self.obj.hole.pos.y, HOLE_RADIUS)

        
################################################################################
        
class HCushion( phylib.phylib_object ):

    def __init__( self, y ):
        phylib.phylib_object.__init__( self,
                                       phylib.PHYLIB_HCUSHION,
                                       0,
                                       None, None, None,
                                       0.0, 
                                       y)
        
        self.__class__ = HCushion

    def svg( self ):
        if (self.obj.hcushion.y == 0):
            y = -25
        else:
            y = 2700

        return """ <rect width="1400" height="25" x="-25" y="%d" fill="darkgreen" />\n""" % (y)


################################################################################
        
class VCushion( phylib.phylib_object ):

    def __init__( self, x ):

        phylib.phylib_object.__init__( self,
                                       phylib.PHYLIB_VCUSHION,
                                       0,
                                       None, None, None,
                                       x,
                                       0.0)
        
        self.__class__ = VCushion
        self.x = x
        
    def svg( self ):
        if (self.obj.vcushion.x == 0):
            x = -25
        else:
            x = 1350

        return """ <rect width="25" height="2750" x="%d" y="-25" fill="darkgreen" />\n""" % (x)
    

################################################################################

class Table( phylib.phylib_table ):
    """
    Pool table class.
    """

    def __init__( self ):
        """
        Table constructor method.
        This method call the phylib_table constructor and sets the current
        object index to -1.
        """
        phylib.phylib_table.__init__( self )
        self.current = -1

    def __iadd__( self, other ):
        """
        += operator overloading method.
        This method allows you to write "table+=object" to add another object
        to the table.
        """
        self.add_object( other )
        return self

    def __iter__( self ):
        """
        This method adds iterator support for the table.
        This allows you to write "for object in table:" to loop over all
        the objects in the table.
        """
        return self

    def __next__( self ):
        """
        This provides the next object from the table in a loop.
        """
        self.current += 1  # increment the index to the next object
        if self.current < MAX_OBJECTS:   # check if there are no more objects
            return self[ self.current ]  # return the latest object

        # if we get there then we have gone through all the objects
        self.current = -1    # reset the index counter
        raise StopIteration  # raise StopIteration to tell for loop to stop

    def __getitem__( self, index ):
        """
        This method adds item retreivel support using square brackets [ ] .
        It calls get_object (see phylib.i) to retreive a generic phylib_object
        and then sets the __class__ attribute to make the class match
        the object type.
        """
        result = self.get_object( index ) 
        if result==None:
            return None
        if result.type == phylib.PHYLIB_STILL_BALL:
            result.__class__ = StillBall
        if result.type == phylib.PHYLIB_ROLLING_BALL:
            result.__class__ = RollingBall
        if result.type == phylib.PHYLIB_HOLE:
            result.__class__ = Hole
        if result.type == phylib.PHYLIB_HCUSHION:
            result.__class__ = HCushion
        if result.type == phylib.PHYLIB_VCUSHION:
            result.__class__ = VCushion
        return result

    def __str__( self ):
        """
        Returns a string representation of the table that matches
        the phylib_print_table function from A1Test1.c.
        """
        result = ""    # create empty string
        result += "time = %6.1f;\n" % self.time    # append time
        for i,obj in enumerate(self): # loop over all objects and number them
            result += "  [%02d] = %s\n" % (i,obj)  # append object description
        return result;  # return the string

    def segment( self ):
        """
        Calls the segment method from phylib.i (which calls the phylib_segment
        functions in phylib.c.
        Sets the __class__ of the returned phylib_table object to Table
        to make it a Table object.
        """
        result = phylib.phylib_table.segment( self )
        if result:
            result.__class__ = Table
            result.current = -1
        return result
    
    # get the first HTML page for a table
    def first_html( self, curr_player_name ):
        html = FIRST_HEADER % curr_player_name
        for i in range( 26 ):
            if self[i] != None:
                html += self[i].svg()
        html += FOOTER

        return html
    
    # get only the HTML div tag for a given table
    def html( self, msg ):
        html = HEADER % msg
        for i in range( 26 ):
            if self[i] != None:
                html += self[i].svg()
        html += FOOTER

        return html

    def roll( self, t ):
        new = Table()

        for ball in self:
            
            if isinstance( ball, RollingBall ):
                # create a new ball with the same number as the old ball
                new_ball = RollingBall( ball.obj.rolling_ball.number,
                                        Coordinate(0,0),
                                        Coordinate(0,0),
                                        Coordinate(0,0) )
                # compute where it rolls to
                phylib.phylib_roll( new_ball, ball, t )
                # add ball to table
                new += new_ball

            if isinstance( ball, StillBall ):
                # create a new ball with the same number and pos as the old ball
                new_ball = StillBall( ball.obj.still_ball.number,
                                      Coordinate( ball.obj.still_ball.pos.x,
                                        ball.obj.still_ball.pos.y ) )
                # add ball to table
                new += new_ball
        # return table
        return new
    

    # This method finds the cue ball from the Ball table (number zero). It extracts the position
    # from the table and assigns the velocity according to the method parameters (which come from
    # the shoot method). It also assigns the number.
    def set_cue_ball( self, xvel, yvel ):

        cue_ball = None

        # find the position of the cue ball in the table
        for i in range( MAX_OBJECTS ):
            if self[i] != None and self[i].__class__ == StillBall:
                if self[i].obj.still_ball.number == 0:
                    cue_ball = self[i]
                    xpos = cue_ball.obj.still_ball.pos.x # get the original positions
                    ypos = cue_ball.obj.still_ball.pos.y
                    cue_ball.type = phylib.PHYLIB_ROLLING_BALL # update the type / class
                    cue_ball.__class__ = RollingBall
                    cue_ball.obj.still_ball.pos.x = xpos # reset the positions
                    cue_ball.obj.still_ball.pos.y = ypos
            elif self[i] != None and self[i].__class__ == RollingBall:
                if self[i].obj.still_ball.number == 0:
                    cue_ball = self[i]

        # if we found the cue ball, update its attributes (velocity and acceleration)
        cue_ball.obj.rolling_ball.vel.x = xvel 
        cue_ball.obj.rolling_ball.vel.y = yvel 
        # calculate the acceleration
        cue_ball.obj.rolling_ball.acc.x = (-1 * xvel) / math.sqrt( xvel * xvel + yvel * yvel ) * DRAG
        cue_ball.obj.rolling_ball.acc.y = (-1 * yvel) / math.sqrt( xvel * xvel + yvel * yvel ) * DRAG

        # set the number
        cue_ball.obj.rolling_ball.number = 0      

        return cue_ball
    
    # this methods finds and returns the cue ball in the table as is
    def get_cue_ball( self ):
        for i in range( MAX_OBJECTS ):
            if self[i] != None and self[i].__class__ == StillBall and self[i].obj.still_ball.number == 0:
                    return self[i]
            elif self[i] != None and self[i].__class__ == RollingBall and self[i].obj.rolling_ball.number == 0:
                    return self[i]
        return None
    
    # this method calculates the number of low/dark balls (numbered 1-7) on the table
    def num_low_balls( self ):
        count = 0
        for i in range (MAX_OBJECTS):
            if self[i] != None and \
                ((self[i].__class__ == StillBall and self[i].obj.still_ball.number >= 1 and self[i].obj.still_ball.number <= 7)\
                 or (self[i].__class__ == RollingBall and self[i].obj.rolling_ball.number >= 1 and self[i].obj.rolling_ball.number <= 7)):
                count += 1
        return count
    
    # this method calculates the number of high/light balls (numbered 9-15) on the table
    def num_high_balls( self ):
        count = 0
        for i in range (MAX_OBJECTS):
            if self[i] != None and \
                ((self[i].__class__ == StillBall and self[i].obj.still_ball.number >= 9 and self[i].obj.still_ball.number <= 15)\
                 or (self[i].__class__ == RollingBall and self[i].obj.rolling_ball.number >= 9 and self[i].obj.rolling_ball.number <= 15)):
                count += 1
        return count
    
    # this method checks whether the 8ball is on the table
    def has_8ball( self ):
        for i in range (MAX_OBJECTS):
            if self[i] != None and \
                ((self[i].__class__ == StillBall and self[i].obj.still_ball.number == 8) or \
                 (self[i].__class__ == RollingBall and self[i].obj.rolling_ball.number == 8)):
                return True
        return False
    
    # this method checks whether the cue ball is on the table
    def has_cue_ball( self ):
        for i in range (MAX_OBJECTS):
            if self[i] != None and \
                ((self[i].__class__ == StillBall and self[i].obj.still_ball.number == 0) or \
                 (self[i].__class__ == RollingBall and self[i].obj.rolling_ball.number == 0)):
                return True
        return False


################################################################################

class Database():

    # creates a database connection to 'phylib.db', deleting the old database if reset = True
    def __init__( self, reset = False ):
        if reset == True and os.path.exists( 'phylib.db' ):
            os.remove( 'phylib.db' )

        self.conn = sqlite3.connect( 'phylib.db' )

    # creates all of the tables for the database
    def createDB( self ):
        cur = self.conn.cursor()

        # create the Ball table
        table = cur.execute( """ SELECT NAME FROM sqlite_master
                                    WHERE NAME = 'Ball'; """ ).fetchall()
        if table == []:
            # each row in this table represents a specific ball at a specific time
            cur.execute( """ CREATE TABLE Ball
                              ( BALLID  INTEGER     PRIMARY KEY     NOT NULL,
                                BALLNO  INTEGER     NOT NULL,
                                XPOS    FLOAT       NOT NULL,
                                YPOS    FLOAT       NOT NULL,
                                XVEL    FLOAT,
                                YVEL    FLOAT );""" )
        

        # create the TTable table
        table = cur.execute( """ SELECT NAME FROM sqlite_master
                                    WHERE NAME = 'TTable'; """ ).fetchall()
        if table == []:
            # each row in this table represents a specific table at a specific time
            cur.execute( """ CREATE TABLE TTable
                              ( TABLEID INTEGER     PRIMARY KEY     NOT NULL,
                                TIME    FLOAT       NOT NULL );""" )
        

        # create the BallTable table
        table = cur.execute( """ SELECT NAME FROM sqlite_master
                                    WHERE NAME = 'BallTable'; """ ).fetchall()
        if table == []:
            # this table connects the balls to the tables via their IDs
            cur.execute( """CREATE TABLE BallTable 
                              ( BALLID  INTEGER         NOT NULL,
                                TABLEID INTEGER         NOT NULL,
                                FOREIGN KEY (BALLID)    REFERENCES Ball,
                                FOREIGN KEY (TABLEID)   REFERENCES TTable );""" )


        # create the Shot table
        table = cur.execute( """ SELECT NAME FROM sqlite_master
                                    WHERE NAME = 'Shot'; """ ).fetchall()
        if table == []:
            # a row in this table represents one shot through the player and the game
            # which it occurs; shots are assumed to be in order of the SHOTIDs
            cur.execute( """CREATE TABLE Shot
                              ( SHOTID      INTEGER     PRIMARY KEY   NOT NULL,
                                PLAYERID    INTEGER     NOT NULL,
                                GAMEID      INTEGER     NOT NULL,
                                FOREIGN KEY (PLAYERID)  REFERENCES Player,
                                FOREIGN KEY (GAMEID)    REFERENCES Game );""" )
        

        # create the TableShot table
        table = cur.execute( """ SELECT NAME FROM sqlite_master
                                    WHERE NAME = 'TableShot'; """ ).fetchall()
        if table == []:
            # this table connects table shots to tables where tables are in order
            cur.execute( """CREATE TABLE TableShot
                              ( TABLEID     INTEGER     NOT NULL,
                                SHOTID      INTEGER     NOT NULL,
                                FOREIGN KEY (TABLEID)   REFERENCES TTable,
                                FOREIGN KEY (SHOTID)    REFERENCES Shot );""" )
        

        # create the Game table
        table = cur.execute( """ SELECT NAME FROM sqlite_master
                                    WHERE NAME = 'Game'; """ ).fetchall() 
        if table == []:     
            # this table connects game IDs to game names
            cur.execute( """CREATE TABLE Game
                              ( GAMEID      INTEGER     PRIMARY KEY   NOT NULL,
                                GAMENAME    VARCHAR(64) NOT NULL );""" )


        # create the Player table
        table = cur.execute( """ SELECT NAME FROM sqlite_master
                                    WHERE NAME = 'Player'; """ ).fetchall() 
        if table == []: 
            # this table connects players to games, and assumes players with smaller
            # IDs go first
            cur.execute( """CREATE TABLE Player
                              ( PLAYERID    INTEGER     PRIMARY KEY   NOT NULL,
                                GAMEID      INTEGER     NOT NULL,
                                PLAYERNAME  VARCHAR(64) NOT NULL,
                                FOREIGN KEY (GAMEID)    REFERENCES Game );""" )

        cur.close()
        self.conn.commit()

    # this method returns a table object (from A2) that begins with the standard cushions
    # and holes. It then adds balls with ballids in the BallTable with a tableid matching 
    # the method argument. Ball attributes should be received from the ball table, and balls
    # with no speed should be instantiated as still. Accelerations for balls should be set
    # the in the same way as in A2. If the tableid is not in BallTable then we return None.
    def readTable( self, tableID ):
        cur = self.conn.cursor()

        tableID += 1

        # make the table object
        table = Table( )

        # check if the tableID exists in BallTable
        data = cur.execute( """ SELECT * FROM BallTable
                                    WHERE BallTable.TABLEID = %d; """ % (tableID) )
        row = data.fetchone() # get the first row
        # if there is nothing to read, return None
        if row == None:
            return None 
        
        # get the table matching the ID
        data = cur.execute( """ SELECT * FROM Ball, TTable, BallTable
                                    WHERE Ball.BALLID = BallTable.BALLID
                                    AND TTable.TABLEID = BallTable.TABLEID
                                    AND TTable.TABLEID = %d; """ % (tableID) )
        
        # iterate over the rows in the new table following the form: Ball - TTable - BallTable
        row = data.fetchone()
        # get the time (this only has to be done once per table)
        table.time = row[7]
        while row != None:
            # access the data to form the balls from the row tuple
            if row[4] == None: # we have a still ball
                sb = StillBall( row[1], Coordinate( row[2], row[3] ) )
                table += sb
            else: # we have a rolling ball
                velx = row[4]
                vely = row[5]
                if math.sqrt( velx * velx + vely * vely ) > VEL_EPSILON: # check on the acceleration
                    accx = -1 * velx / math.sqrt( velx * velx + vely * vely ) * DRAG
                    accy = -1 * vely / math.sqrt( velx * velx + vely * vely ) * DRAG
                    rb = RollingBall( row[1], Coordinate( row[2], row[3] ), Coordinate( velx, vely ), Coordinate( accx, accy ) )
                else:
                    rb = RollingBall( row[1], Coordinate( row[2], row[3] ), Coordinate( velx, vely ), Coordinate( 0, 0 ) )
                table += rb

            row = data.fetchone() # get the next row in the table
            
        cur.close()
        self.conn.commit()
        
        # finally return the table
        return table

    # this method writes the table to the database such that it is perfectly readable by
    # readTable. It returns the tableid.
    def writeTable( self, table ):
        cur = self.conn.cursor()

        # write the table to the 'Table' table
        cur.execute( """ INSERT 
                                INTO TTable ( TIME )
                                  VALUES     ( %f );""" % table.time )
        # get the tableid
        tableid = cur.lastrowid
        
        # add the balls to the 'Ball' table
        for i in range (MAX_OBJECTS):
            if table[i].__class__ == StillBall or table[i].__class__ == RollingBall:
                if table[i].__class__ == StillBall:
                    number = table[i].obj.still_ball.number
                    pos = table[i].obj.still_ball.pos
                    cur.execute( """ INSERT
                                        INTO Ball ( BALLNO, XPOS, YPOS, XVEL, YVEL ) 
                                          VALUES  ( %d,     %f,   %f,   NULL, NULL );""" % ( number, pos.x, pos.y ) )
                else:
                    number = table[i].obj.rolling_ball.number
                    pos = table[i].obj.rolling_ball.pos
                    vel = table[i].obj.rolling_ball.vel
                    cur.execute( """ INSERT
                                        INTO Ball ( BALLNO, XPOS, YPOS, XVEL, YVEL ) 
                                          VALUES  ( %d,     %f,   %f,   %f,   %f   );""" % ( number, pos.x, pos.y, vel.x, vel.y ) )
                
                # get the ballid
                ballid = cur.lastrowid
                # connect the ball to the table
                cur.execute( """ INSERT
                                    INTO BallTable ( BALLID, TABLEID )
                                      VALUES       ( %d,     %d      );""" % ( ballid, tableid ) )
                
        cur.close()
        self.conn.commit()

        # adjust the table indexes to start at zero
        return tableid - 1
    
    # this method calls commit and close on the connection
    def close( self ):
        self.conn.commit()
        self.conn.close()

    # This method supports the Game class by getting the game name, and the playerNames from a given
    # gameID. It returns the values in tripple of the form ( gameName, player1Name, player2Name ).
    def getGame( self, gameID ):
        cur = self.conn.cursor()

        gameID += 1 # add one for the SQL IDs beginning at zero
        data = cur.execute( """ SELECT Game.GAMENAME, Player.PLAYERNAME FROM Player, Game
                                    WHERE Player.GAMEID = Game.GAMEID AND Game.GAMEID = %d
                                    ORDER BY Player.PLAYERID; """ % gameID )
        # we should get a table with two rows of the form: PLAYERNAME, GAMENAME
        row = data.fetchone()
        gameName = row[0]
        player1Name = row[1]
        row = data.fetchone()
        player2Name = row[1]

        cur.close()
        self.conn.commit()

        return ( gameName, player1Name, player2Name )
    
    # This method supports the Game class by adding the gameName, player1Name, and player2Name to the
    # database. The gameName is added to the Game table and the player names are added to the Player
    # table. The player1Name must be added first so that it gets the lower ID.
    def setGame( self, gameName, player1Name, player2Name ):
        cur = self.conn.cursor()

        cur.execute( """ INSERT
                            INTO Game ( GAMENAME )
                              VALUES  ( '%s' );""" % gameName )
        # get the gameID
        gameID = cur.lastrowid

        cur.execute( """ INSERT
                            INTO Player ( GAMEID, PLAYERNAME )
                              VALUES    ( %d,     '%s'       ); """ % ( gameID, player1Name ) )
        cur.execute( """ INSERT
                            INTO Player ( GAMEID, PLAYERNAME )
                              VALUES    ( %d,     '%s'       ); """ % ( gameID, player2Name ) )

        cur.close()
        self.conn.commit()

        # return the gameID - 1 (since SQL IDs begin at 1)
        return gameID - 1
    
    # This method adds a shot to the Shot table using the gameID plus one, and the playerID from the
    # playerName.
    def newShot( self, gameName, playerName ):
        cur = self.conn.cursor()

        # start by getting the playerName
        data = cur.execute( """ SELECT Player.PLAYERID FROM Player
                                    WHERE Player.PLAYERNAME = '%s'
                                    ORDER BY Player.PLAYERID DESC; """ % playerName ).fetchone()
        playerID = data[0]

        # next get the gameID
        data = cur.execute( """ SELECT Game.GAMEID FROM Game
                                    WHERE Game.GAMENAME = '%s'
                                    ORDER BY Game.GAMEID DESC; """ % gameName ).fetchone()
        gameID = data[0]

        cur.execute( """ INSERT
                            INTO Shot ( PLAYERID, GAMEID )
                              VALUES  ( %d,       %d     ); """ % ( playerID, gameID ) )
        shotID = cur.lastrowid

        cur.close()
        self.conn.commit()

        return shotID - 1
    
    # This is a helper method for the last part of the shoot method in the Game class that adds a
    # new entry to the TableShot table given the tableID and the shotID.
    def newTableShot( self, tableID, shotID ):
        cur = self.conn.cursor()

        tableID += 1
        shotID += 1

        cur.execute( """ INSERT
                            INTO TableShot ( TABLEID, SHOTID )
                              VALUES       ( %d,       %d    )""" % ( tableID, shotID ) )

        cur.close()
        self.conn.commit()

    # this method resets the database (deletes 'phylib.db')
    def reset( self ):
        if os.path.exists( 'phylib.db' ):
            os.remove( 'phylib.db' )

        self.conn = sqlite3.connect( 'phylib.db' )
        self.createDB()

                

################################################################################
            
class Game():

    # This constructor can be called in exactly one of two ways: with an interger gameID value and
    # all other parameters set to None, or with gameID set to None and string values for all other 
    # parameters.
    def __init__( self, gameID = None, gameName = None, player1Name = None, player2Name = None ):
        # create a database attribute
        self.db = Database( True )
        self.db.createDB()

        # check for the first case
        if gameID.__class__ == int and gameName == None and player1Name == None and player2Name == None:
            # In this case the values of gameName, player1Name, and player2Name should be recevied from
            # the tables. Player one's name should come from the lower ID.

            self.gameID = gameID

            # we get a tripple from the database class of the form ( gameName, player1Name, player2Name )
            values = self.db.getGame( gameID )
            # extract the values from the tripple
            self.gameName = values[0]
            self.player1Name = values[1]
            self.player2Name = values[2]

        elif gameID == None and gameName.__class__ == str and player1Name.__class__ == str and\
                                                              player2Name.__class__ == str:
            # In this case all three attributes will be added as class variables and one new row will be
            # added to the Game table, and two to the Player table to store the data.

            self.gameName = gameName
            self.player1Name = player1Name
            self.player2Name = player2Name

            # call the helper method of the Database class
            self.gameID = self.db.setGame( gameName, player1Name, player2Name )

        else:
            raise TypeError

    # This method begins by adding a new entry to the Shot table for the current game (gameID is a class
    # variable) and the playerID given by the playerName. Next the method finds the information for the
    # cue ball (number zero) FROM THE TABLE OBJECT. Next we call segment repeatedly until the table (it 
    # returns) is None. In the segment loop we calculate the total time elapsed (between two segments),
    # divide that by FRAME_INTERVAL, and round up to the nearest integer. We then loop for the elapsed
    # time for a given segment, multiply that number by FRAME_INTERVAL and pass it to roll. We get back
    # a new table object whose time gets set to the number which was given as a parameter to roll.
    def shoot( self, gameName, playerName, table, xvel, yvel ):
        # We start with adding to the shot table. This is done in a helper method of the Database class.
        # The method returns the shotID.
        shotID = self.db.newShot( gameName, playerName )

        # get the cue ball
        cue_ball = table.set_cue_ball( xvel, yvel )

        # repeatedly call segment, tracking the time between each two segments.
        next_table = table
        while next_table != None:
            initial_time = table.time
            next_table = table.segment()
            if next_table != None:
                final_time = next_table.time
                time_elapsed = final_time - initial_time
                frames = math.floor( time_elapsed / FRAME_INTERVAL )

                for i in range( frames ): # for each frame ...
                    inner_table = table
                    t = i
                    t *= FRAME_INTERVAL
                    inner_table = table.roll( t ) # roll the balls for the table
                    inner_table.time = initial_time + t # get the correct time
                    tableID = self.db.writeTable( inner_table )
                    self.db.newTableShot( tableID, shotID )   
            if next_table != None:
                table = next_table

        tableID = self.db.writeTable( table ) # write the last table (after the segments)
        self.db.newTableShot( tableID, shotID )
        # return a pair with the last table and its ID in the database
        return ( table, tableID )

################################################################################