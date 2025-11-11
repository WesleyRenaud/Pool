from http.server import HTTPServer, BaseHTTPRequestHandler
import sys
from urllib.parse import parse_qs, urlparse

import Physics
import TableMaker # for creating the table to start the game

class MyHandler( BaseHTTPRequestHandler ):
    #####               Class Attributes                #####
    game = None # game object from A3
    curr_table = None
    player1_name = None
    player2_name = None
    # for determining who has the dark balls and who has the light balls
    player1_side = None 
    player2_side = None
    # the number of balls which each player has left to sink
    player1_balls = None
    player2_balls = None
    curr_player_name = player1_name # player one always goes first
    # we keep track of the IDs of the first and last tables in a shot for the browser
    # to be able to determine the number of tables it needs for the animation
    start_index = 0
    end_index = None
    # message used to show the current player, which side is player is on and how many
    # balls each player has left to sink
    message = None
    
    def do_GET( self ):
        parsed = urlparse( self.path )

        # for the home page ...
        if parsed.path in ['/home_page.html']:
            # send a string that has the entire home page of the game, form included
            content = """<HTML>
                        <HEAD>
                            <TITLE> 8Ball </TITLE>
                        </HEAD>
                        <BODY>
                            <form action="play.html" method="post" >
                            <h3> Welcome to 8Ball! </h3>
                            <label for="player1_name">Player 1 Name: </label>
                            <input type="text" id="player1_name" name="player1_name" size="20" />
                            <label for="player2_name">Player 2 Name: </label>
                            <input type="text" id="player2_name" name="player2_name" size="20" />
                            <h3> <input type="submit" value="PLAY!" /> </h3>
                            </form>
                        </BODY>
                        </HTML> """
            self.send_response( 200 )
            self.send_header( 'Content-type', 'text/html' )
            self.send_header( 'Content-length', len( content ) )
            self.end_headers()
            self.wfile.write( bytes( content, 'utf-8' ) )
            fp.close()

        # for the JavaScript ...
        elif parsed.path in ['/myscript.js']:
            # retreive the JavaScript file
            fp = open( '.' + self.path )
            content = fp.read()

            self.send_response( 200 )
            self.send_header( 'Content-type', 'text/javascript' )
            self.send_header( 'Content-length', len( content ) )
            self.end_headers()
            self.wfile.write( bytes( content, 'utf-8' ) )
            fp.close()

        # this get request gets the duration (number of frames) during a shot
        elif parsed.path in[ '/get_duration' ]:
            duration = '%d' % ( MyHandler.end_index - MyHandler.start_index + 1 )

            self.send_response( 200 )
            self.send_header( 'Content-type', 'text/html' )
            self.send_header( 'Content-length', len( duration ) )
            self.end_headers()
            self.wfile.write( bytes( duration, 'utf-8' ) )

        # for invalid get requests ...
        else:
            self.send_response( 404 )
            self.end_headers()
            self.wfile.write( bytes( '404: File %s not found' % self.path, 'utf-8' ) )


    def do_POST( self ):
        parsed = urlparse( self.path )

        # This is the POST request for starting the game and for performing a shot
        if parsed.path in [ '/play.html' ]:
            # get the players' names
            length = int( self.headers['content-length'] )
            postvars = dict( parse_qs( self.rfile.read(length).decode ('utf8') ) ) 
            try: # if we receive the player names via the form, the game is just starting       
                MyHandler.player1_name = str( postvars['player1_name'][0] )
                MyHandler.player2_name = str( postvars['player2_name'][0] )
                MyHandler.curr_player_name = MyHandler.player1_name # always start with player 1

                # create a game object
                MyHandler.game = Physics.Game( gameName='Pool', player1Name=MyHandler.player1_name, player2Name=MyHandler.player2_name )

                # make the table and write the svg
                MyHandler.curr_table = TableMaker.create_table()
                MyHandler.message =  """<table style="margin-left: auto; margin-right: auto; border: 1px solid black; border-collapse: collapse;">
                                            <thead>
                                                <tr>
                                                    <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Name </th>
                                                    <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Side </th>
                                                    <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Balls </th>
                                                </tr>
                                            </thead>
                                            <tbody>
                                                <tr>
                                                    <th scope="row" style="border: 1px solid black; border-collapse: collapse" > %s </th>
                                                    <td style="border: 1px solid black; border-collapse: collapse" > NA </td>
                                                    <td style="border: 1px solid black; border-collapse: collapse" > NA </td>
                                                </tr>
                                                    <tr>
                                                    <th scope="row" style="border: 1px solid black; border-collapse: collapse" > %s </th>
                                                    <td style="border: 1px solid black; border-collapse: collapse" > NA </td>
                                                    <td style="border: 1px solid black; border-collapse: collapse" > NA </td>
                                                </tr>
                                            </tbody>
                                        </table>
                                        <br><br> %s's Turn!""" \
                                                                    % ( MyHandler.player1_name, MyHandler.player2_name, \
                                                                        MyHandler.curr_player_name ) 
                table_string = MyHandler.curr_table.first_html( MyHandler.message ) # parse the message into the HTML

                # send the HTML file with the table
                self.send_response( 200 )
                self.send_header( 'Content-type', 'text/html' )
                self.send_header( 'Content-length', len( table_string ) )
                self.end_headers()
                self.wfile.write( bytes( table_string, 'utf-8' ) )

            except: # if we don't receive the player names then we are performing a shot ...
                vel_x = float( postvars['x_velocity'][0] ) # get the velocities
                vel_y = float( postvars['y_velocity'][0] )

                # get the cue ball from the previous table incase it gets sunk and we must reset it
                previous_cue_ball = MyHandler.curr_table.get_cue_ball()
                if previous_cue_ball.__class__ == Physics.StillBall:
                    cue_ball = Physics.StillBall( previous_cue_ball.obj.still_ball.number, Physics.Coordinate\
                                                 ( previous_cue_ball.obj.still_ball.pos.x, previous_cue_ball.obj.still_ball.pos.y ) )
                else:
                    cue_ball = Physics.StillBall( previous_cue_ball.obj.rolling_ball.number, Physics.Coordinate\
                                                 ( previous_cue_ball.obj.still_ball.pos.x, previous_cue_ball.obj.rolling_ball.pos.y ) )
                # call the 'shoot()' method from A3 which now returns a tuple of the form: ( <last_table>, <last_table_ID> )
                shoot_data = MyHandler.game.shoot( 'Pool', self.curr_player_name, MyHandler.curr_table, vel_x, vel_y )
                next_table = shoot_data[0] # get the last table
                # if we are not on the first shot, set the first index of this shot to directly proceed the IDs of the last shot
                if MyHandler.end_index != None:
                    MyHandler.start_index = MyHandler.end_index + 1
                MyHandler.end_index = shoot_data[1] # get the end index from 'shoot()'


                #####               Shot Aftermath Logic                #####


                ## We begin by considering all cases in which the game is now over ##

                # check if the 8ball was sunk; if it was and the current player has sunk all of their balls, they
                # have one, and if they have not, they have lost
                if not next_table.has_8ball():
                    # for each possible current player, check if they have sunk all of their balls
                    if MyHandler.curr_player_name == MyHandler.player1_name:
                        if MyHandler.player1_balls == 0: # if they have, they win
                            MyHandler.message = """<br><br><br><br> %s Wins!<br> """ % MyHandler.player1_name
                        else: # if they have not, then they lose
                            MyHandler.message = """<br><br><br><br> %s Wins!<br> """ % MyHandler.player2_name
                    else:
                        if MyHandler.player2_balls == 0:
                            MyHandler.message = """<br><br><br><br> %s Wins!<br> """ % MyHandler.player2_name
                        else:
                            MyHandler.message = """<br><br><br><br> %s Wins!<br> """ % MyHandler.player1_name

                    # send the headers over as nothing more is to be done considering the shot
                    self.send_response( 200 )
                    self.send_header( 'Content-type', 'text/html' )
                    self.send_header( 'Content-length', 0 )
                    self.end_headers()


                else: # is the game is not over ...
                    ## We start by considering the cases where the players have not yet been assigned sides ##

                    if MyHandler.player1_side == None and MyHandler.player2_side == None:
                        # for each side, check if any balls were sunk and if there were, see who the current player is
                        # to assign them to that side
                        if next_table.num_low_balls() < 7 and next_table.num_low_balls() <= next_table.num_high_balls():
                            if MyHandler.curr_player_name == MyHandler.player1_name:
                                MyHandler.player1_side = 'LOW'
                                MyHandler.player1_balls = next_table.num_low_balls()
                                MyHandler.player2_side = 'HIGH'
                                MyHandler.player2_balls = next_table.num_high_balls()
                            
                            else:
                                MyHandler.player1_side = 'HIGH'
                                MyHandler.player1_balls = next_table.num_high_balls()
                                MyHandler.player2_side = 'LOW'
                                MyHandler.player2_balls = next_table.num_low_balls()

                        elif next_table.num_high_balls() < next_table.num_low_balls():
                            if MyHandler.curr_player_name == MyHandler.player1_name:
                                MyHandler.player1_side = 'HIGH'
                                MyHandler.player1_balls = next_table.num_high_balls()
                                MyHandler.player2_side = 'LOW'
                                MyHandler.player2_balls = next_table.num_low_balls()
                            
                            else:
                                MyHandler.player1_side = 'LOW'
                                MyHandler.player1_balls = next_table.num_low_balls()
                                MyHandler.player2_side = 'HIGH'
                                MyHandler.player2_balls = next_table.num_high_balls()

                        # in the 'else' case no balls were sunk so the other player takes a shot (becomes the current)
                        # player
                        else:
                            if MyHandler.curr_player_name == MyHandler.player1_name:
                                MyHandler.curr_player_name = MyHandler.player2_name
                            else:
                                MyHandler.curr_player_name = MyHandler.player1_name

                    ## Now we are into the cases for the middle of the game ##

                    # we need to check whether the current player sunk any of their balls; if they did, they get another
                    # turn
                    else:
                        if MyHandler.curr_player_name == MyHandler.player1_name: # check if player 1 sunk any of their balls
                            if (MyHandler.player1_side == 'LOW' and next_table.num_low_balls() < MyHandler.player1_balls) or \
                                    (MyHandler.player1_side == 'HIGH' and next_table.num_high_balls() < MyHandler.player1_balls):
                                MyHandler.curr_player_name = MyHandler.player1_name
                            else:
                                MyHandler.curr_player_name = MyHandler.player2_name
                        else:
                            if (MyHandler.player2_side == 'LOW' and next_table.num_low_balls() < MyHandler.player2_balls) or \
                                    (MyHandler.player2_side == 'HIGH' and next_table.num_high_balls() < MyHandler.player2_balls):
                                MyHandler.curr_player_name = MyHandler.player2_name
                            else:
                                MyHandler.curr_player_name = MyHandler.player1_name
                    
                    # update the players' ball counts
                    if MyHandler.player1_side == 'LOW':
                        MyHandler.player1_balls = next_table.num_low_balls()
                        MyHandler.player2_balls = next_table.num_high_balls()
                    elif MyHandler.player1_side == 'HIGH':
                        MyHandler.player1_balls = next_table.num_high_balls()
                        MyHandler.player2_balls = next_table.num_low_balls()


                    # set a message variable for HTML text displaying each player's side and their number of balls
                    if MyHandler.player1_side == 'LOW':
                        MyHandler.message =  """<table style="margin-left: auto; margin-right: auto; border: 1px solid black; border-collapse: collapse;" >
                                                    <thead>
                                                        <tr>
                                                            <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Name </th>
                                                            <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Side </th>
                                                            <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Balls </th>
                                                        </tr>
                                                    </thead>
                                                    <tbody>
                                                        <tr>
                                                            <th scope="row" style="border: 1px solid black; border-collapse: collapse" > %s </th>
                                                            <td style="border: 1px solid black; border-collapse: collapse" > LOW </td>
                                                            <td style="border: 1px solid black; border-collapse: collapse" > %d </td>
                                                        </tr>
                                                            <tr>
                                                            <th scope="row" style="border: 1px solid black; border-collapse: collapse" > %s </th>
                                                            <td style="border: 1px solid black; border-collapse: collapse" > HIGH </td>
                                                            <td style="border: 1px solid black; border-collapse: collapse" > %d </td>
                                                        </tr>
                                                    </tbody>
                                                </table>
                                                <br><br> %s's Turn! """ \
                                                                    % ( MyHandler.player1_name, MyHandler.player1_balls, \
                                                                        MyHandler.player2_name, MyHandler.player2_balls, \
                                                                        MyHandler.curr_player_name ) 
                    elif MyHandler.player1_side == 'HIGH':
                        MyHandler.message =  """<table style="margin-left: auto; margin-right: auto; border: 1px solid black; border-collapse: collapse" >
                                                <thead>
                                                    <tr>
                                                        <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Name </th>
                                                        <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Side </th>
                                                        <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Balls </th>
                                                    </tr>
                                                </thead>
                                                <tbody>
                                                    <tr>
                                                        <th scope="row" style="border: 1px solid black; border-collapse: collapse" > %s </th>
                                                        <td style="border: 1px solid black; border-collapse: collapse" > HIGH </td>
                                                        <td style="border: 1px solid black; border-collapse: collapse" > %d </td>
                                                    </tr>
                                                        <tr>
                                                        <th scope="row"> %s </th>
                                                        <td style="border: 1px solid black; border-collapse: collapse" > LOW </td>
                                                        <td style="border: 1px solid black; border-collapse: collapse" > %d </td>
                                                    </tr>
                                                </tbody>
                                            </table>
                                            <br><br> %s's Turn! """ \
                                                                    % ( MyHandler.player1_name, MyHandler.player1_balls, \
                                                                        MyHandler.player2_name, MyHandler.player2_balls, \
                                                                        MyHandler.curr_player_name ) 
                    
                    else:
                        MyHandler.message =  """<table style="margin-left: auto; margin-right: auto; border: 1px solid black; border-collapse: collapse;" >
                                                    <thead>
                                                        <tr>
                                                            <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Name </th>
                                                            <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Side </th>
                                                            <th scope="col" style="border: 1px solid black; border-collapse: collapse" > Balls </th>
                                                        </tr>
                                                    </thead>
                                                    <tbody>
                                                        <tr>
                                                            <th scope="row" style="border: 1px solid black; border-collapse: collapse" > %s </th>
                                                            <td style="border: 1px solid black; border-collapse: collapse" > NA </td>
                                                            <td style="border: 1px solid black; border-collapse: collapse" > NA </td>
                                                        </tr>
                                                            <tr>
                                                            <th scope="row" style="border: 1px solid black; border-collapse: collapse" > %s </th>
                                                            <td style="border: 1px solid black; border-collapse: collapse" > NA </td>
                                                            <td style="border: 1px solid black; border-collapse: collapse" > NA </td>
                                                        </tr>
                                                    </tbody>
                                                </table>
                                                <br><br> %s's Turn! """ \
                                                                    % ( MyHandler.player1_name, MyHandler.player2_name, \
                                                                        MyHandler.curr_player_name )                    
                    

                    # if the cue ball was sunk, add the previous cue ball to the table and write the new table to the database
                    if not next_table.has_cue_ball():
                        cue_ball.__class__ = Physics.StillBall
                        next_table += cue_ball
                        MyHandler.end_index += 1
                        self.game.db.writeTable( next_table )
                    MyHandler.curr_table = next_table
                    
                    # send an 'ok' header
                    self.send_response( 200 )
                    self.send_header( 'Content-type', 'text/html' )
                    self.send_header( 'Content-length', 0 )
                    self.end_headers()

        # for a table snapshot ...
        elif parsed.path in[ '/table.html' ]:
            table = self.game.db.readTable( MyHandler.start_index ) # read the next table for the current shot
            MyHandler.start_index += 1 # move to the next table
            table_string = table.html( MyHandler.message )

            self.send_response( 200 )
            self.send_header( 'Content-type', 'text/html' )
            self.send_header( 'Content-length', len( table_string ) )
            self.end_headers()
            self.wfile.write( bytes( table_string, 'utf-8' ) )

if __name__ == '__main__':
    httpd = HTTPServer( ( 'localhost', int(sys.argv[1]) ), MyHandler )
    print( 'Server listing in port:  ', int(sys.argv[1]) )
    httpd.serve_forever()