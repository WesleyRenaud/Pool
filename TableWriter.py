# This file has one function which takes a Table object as input and creates an html
# page with the necessary mouse events to be used to play pool.

def write_table( table, index, curr_player_name ):
    html = table.html( curr_player_name )
    fp = open( "table%s.html" % index, "w" )
    
    fp.write( html )