# This file has one function which creates a table for the start of the pool game.
# It ends by returning said table.

import math;
import random;

import Physics;

# this nudge function is used to randomly spread out the pool balls, so no two balls
# get hit at exactly the same time
def nudge():
    return random.uniform( -1.5, 1.5 )

# create table object with all of the right balls and make an svg file out of it
def create_table( ):
    table = Physics.Table()


    #####               first row               #####

    # ball 1 (first row)
    pos = Physics.Coordinate( 
                    Physics.TABLE_WIDTH / 2.0,
                    Physics.TABLE_WIDTH / 2.0,
                    )

    sb = Physics.StillBall( 1, pos )
    table += sb

    #####               second row               #####

    # ball 2 (second row, left)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 - (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 2, pos )
    table += sb

    # ball 3 (second row, right)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 + (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 -
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 3, pos )
    table += sb


    #####               third row               #####

    # ball 4 (third row, left)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 - 2 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 2 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 4, pos )
    table += sb

    # ball 5 (third row, middle)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH / 2.0,
                    Physics.TABLE_WIDTH/2.0 - 2 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 8, pos )
    table += sb

    # ball 6 (third row, right)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 + 2 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 2 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 5, pos )
    table += sb


    #####               fourth row               #####

    # ball 7 (fourth row, far left)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 - 3 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 3 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 6, pos )
    table += sb

    # ball 8 (fourth row, middle left)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 - (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 3 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 7, pos )
    table += sb

    # ball 9 (fourth row, middle right)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 + (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 3 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 9, pos )
    table += sb
    # ball 10 (fourth row, far right)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 + 3 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 3 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 10, pos )
    table += sb
    # ball 11 (fifth row, far left) 
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 - 4 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 4 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 11, pos )
    table += sb
    # ball 12 (fifth row, middle left)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 - 2 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 4 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 12, pos )
    table += sb
    # ball 13 (fifth row, middle)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0,
                    Physics.TABLE_WIDTH/2.0 - 4 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 13, pos )
    table += sb

    # ball 14 (fifth row, middle right)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 + 2 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 4 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 14, pos )
    table += sb
    # ball 15 (fifth row, far right)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 + 4 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 4 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 15, pos )
    table += sb

    # cue ball
    pos = Physics.Coordinate( Physics.TABLE_WIDTH/2.0 + random.uniform( -3.0, 3.0 ),
                            Physics.TABLE_LENGTH - Physics.TABLE_WIDTH/2.0 )
    sb = Physics.StillBall( 0, pos )
    table += sb

    return table

def create_small_table():
    table = Physics.Table()


    #####               first row               #####

    # ball 1 (first row)
    pos = Physics.Coordinate( 
                    Physics.TABLE_WIDTH / 2.0,
                    Physics.TABLE_WIDTH / 2.0,
                    )

    sb = Physics.StillBall( 1, pos )
    table += sb

    #####               second row               #####

    # ball 2 (second row, left)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 - (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 2, pos )
    table += sb

    # ball 3 (second row, right)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 + (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 -
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 3, pos )
    table += sb


    #####               third row               #####

    # ball 4 (third row, left)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 - 2 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 2 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 4, pos )
    table += sb

    # ball 5 (third row, middle)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH / 2.0,
                    Physics.TABLE_WIDTH/2.0 - 2 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 8, pos )
    table += sb

    # ball 6 (third row, right)
    pos = Physics.Coordinate(
                    Physics.TABLE_WIDTH/2.0 + 2 * (Physics.BALL_DIAMETER+4.0)/2.0 +
                    nudge(),
                    Physics.TABLE_WIDTH/2.0 - 2 *
                    math.sqrt(3.0)/2.0*(Physics.BALL_DIAMETER+4.0) +
                    nudge()
                    )
    sb = Physics.StillBall( 5, pos )
    table += sb

    # cue ball
    pos = Physics.Coordinate( Physics.TABLE_WIDTH/2.0 + random.uniform( -3.0, 3.0 ),
                            Physics.TABLE_LENGTH - Physics.TABLE_WIDTH/2.0 )
    sb = Physics.StillBall( 0, pos )
    table += sb

    return table