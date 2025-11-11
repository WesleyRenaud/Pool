#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>

#include "phylib.h" 


// Constructor bodies

phylib_coord phylib_new_coord(double x, double y) {
    phylib_coord new_coord;
    new_coord.x = x;
    new_coord.y = y;

    return new_coord;
}

phylib_object *phylib_new_still_ball(unsigned char number, phylib_coord *pos) {
    if (pos == NULL) {
        return NULL;
    }

    phylib_object* new_still_ball = malloc (sizeof (phylib_object));
    if (new_still_ball == NULL) {
        return NULL;
    }
    new_still_ball->type = PHYLIB_STILL_BALL;
    new_still_ball->obj.still_ball.number = number;
    new_still_ball->obj.still_ball.pos = *pos;

    return new_still_ball;
}

phylib_object *phylib_new_rolling_ball(unsigned char number, phylib_coord *pos, phylib_coord *vel, phylib_coord *acc) {
    if (pos == NULL || vel == NULL || acc == NULL) {
        return NULL;
    }

    phylib_object* new_rolling_ball = malloc (sizeof (phylib_object));
    if (new_rolling_ball == NULL) {
        return NULL;
    }
    new_rolling_ball->type = PHYLIB_ROLLING_BALL;
    new_rolling_ball->obj.rolling_ball.number = number;
    new_rolling_ball->obj.rolling_ball.pos = *pos;
    new_rolling_ball->obj.rolling_ball.vel = *vel;
    new_rolling_ball->obj.rolling_ball.acc = *acc;

    return new_rolling_ball;
}

phylib_object *phylib_new_hole(phylib_coord *pos) {
    if (pos == NULL) {
        return NULL;
    }

    phylib_object* new_hole = malloc (sizeof (phylib_object));
    if (new_hole == NULL) {
        return NULL;
    }
    new_hole->type = PHYLIB_HOLE;
    new_hole->obj.hole.pos = *pos;
    return new_hole;
}

phylib_object *phylib_new_hcushion(double y) {
    phylib_object* new_hcushion = malloc (sizeof (phylib_object));
    if (new_hcushion == NULL) {
        return NULL;
    }
    new_hcushion->type = PHYLIB_HCUSHION;
    new_hcushion->obj.hcushion.y = y;
    return new_hcushion;
}

phylib_object *phylib_new_vcushion(double x) {
    phylib_object* new_vcushion = malloc (sizeof (phylib_object));
    if (new_vcushion == NULL) {
        return NULL;
    }
    new_vcushion->type = PHYLIB_VCUSHION;
    new_vcushion->obj.vcushion.x = x;
    return new_vcushion;
}

phylib_table *phylib_new_table(void) {
    phylib_table* new_table = malloc (sizeof (phylib_table));
    if (new_table == NULL) {
        return NULL;
    }
    new_table->time = 0.0;
    //*Creating objects on the table*/
    new_table->object[0] = phylib_new_hcushion(0.0); // "top" horizontal cushion
    new_table->object[1] = phylib_new_hcushion(PHYLIB_TABLE_LENGTH); // "bottom" horizontal cushion
    new_table->object[2] = phylib_new_vcushion(0.0); // "left" vertical cushion
    new_table->object[3] = phylib_new_vcushion(PHYLIB_TABLE_WIDTH); // "right" vertical cushion
    //*Six holes at each corner, and at the midpoints vertically*/
    phylib_coord top_left_hole = phylib_new_coord(0, 0);
    new_table->object[4] = phylib_new_hole(&top_left_hole);
    phylib_coord middle_left_hole = phylib_new_coord(0, PHYLIB_TABLE_LENGTH / 2);
    new_table->object[5] = phylib_new_hole(&middle_left_hole);
    phylib_coord bottom_left_hole = phylib_new_coord(0, PHYLIB_TABLE_LENGTH);
    new_table->object[6] = phylib_new_hole(&bottom_left_hole);
    phylib_coord top_right_hole = phylib_new_coord(PHYLIB_TABLE_WIDTH, 0);
    new_table->object[7] = phylib_new_hole(&top_right_hole);
    phylib_coord middle_right_hole = phylib_new_coord(PHYLIB_TABLE_WIDTH, PHYLIB_TABLE_LENGTH / 2);
    new_table->object[8] = phylib_new_hole(&middle_right_hole);
    phylib_coord bottom_right_hole = phylib_new_coord(PHYLIB_TABLE_WIDTH, PHYLIB_TABLE_LENGTH);
    new_table->object[9] = phylib_new_hole(&bottom_right_hole);
    
    //*Set every other pointer to NULL*/
    for (int i = 10; i < 26; i++) {
        new_table->object[i] = NULL;
    }

    return new_table;
}

// Utility function bodies

/*This function makes a copy of the object pointed to by src and stores it in dest. */
void phylib_copy_object(phylib_object **dest, phylib_object **src) {
    if (src == NULL || dest == NULL) {
        return;
    }

    if (*src == NULL) {
        *dest = NULL;
    } else {
        phylib_object* new_object = malloc (sizeof (phylib_object));
        new_object->type = (*src)->type;
        new_object->obj = (*src)->obj;
        *dest = new_object;
    }
    
}

/*This function makes and returns a new table with the same contents/objects as the table given. */
phylib_table *phylib_copy_table(phylib_table *table) {
    if (table == NULL) {
        return NULL;
    }

    phylib_table *new_table = phylib_new_table();
    new_table->time = table->time;
    if (new_table == NULL) {
        return NULL;
    }
    for (int i = 10; i < 26; i++) {
        phylib_copy_object(&(new_table->object[i]), &(table->object[i]));
    }

    return new_table;
}

/*This function adds a given object to a given table in the first slot in the array that is NULL. */
void phylib_add_object(phylib_table *table, phylib_object *object) {
    if (table == NULL) {
        return;
    }

    int i = 0, found = 0;
    while (i < 26 && !found) {
        if (table->object[i]==NULL) {
            table->object[i] = object;
            found = 1;
        }
        i++;
    }
}

/*This function frees all of the objects on a table, plus the table itself. */
void phylib_free_table(phylib_table *table) {
    if (table == NULL) {
        return;
    }

    for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {
        if (phylib_is_object(table, i)) {
            free (table->object[i]);
            table->object[i] = NULL;
        }
    }
    free (table);
}

/*This function returns a coordinate representing the distance between c1 and c2 by subtracting
   componentwise and then using those values to make a new coordinate. */
phylib_coord phylib_sub(phylib_coord c1, phylib_coord c2) {
    return phylib_new_coord(c1.x - c2.x, c1.y - c2.y);
}

/*This function calculates the length/magnitude of a coordinate using the pythagorean theorem. */
double phylib_length(phylib_coord c) {
    return sqrt(c.x * c.x + c.y * c.y);
}

/*This function calculates the dot product of two coordinates treated as vectors. */
double phylib_dot_product(phylib_coord a, phylib_coord b) {
    return a.x * b.x + a.y * b.y;
}

/*This function calculates the distance between two objects on the table; the specific calculations
    will differ depending on which objects we are considering due to different radii. */
double phylib_distance(phylib_object *obj1, phylib_object *obj2) {
    // if obj1 is not a rolling ball (type = 1) we return -1.0
    if (obj1->type != PHYLIB_ROLLING_BALL || obj1 == NULL || obj2 == NULL) {
        return -1.0;
    }

    // if obj2 is a ball (rolling or still) calculate the distance between them and subtract two ball radii
    if (obj2->type == PHYLIB_STILL_BALL || obj2->type == PHYLIB_ROLLING_BALL) {
        if (obj2->type == PHYLIB_STILL_BALL) {
            phylib_coord coord_difference = phylib_sub(obj1->obj.rolling_ball.pos, obj2->obj.still_ball.pos);
            return phylib_length(coord_difference) - PHYLIB_BALL_DIAMETER;
        } else {
            phylib_coord coord_difference = phylib_sub(obj1->obj.rolling_ball.pos, obj2->obj.rolling_ball.pos);
            return phylib_length(coord_difference) - PHYLIB_BALL_DIAMETER;
        }
    }

    // if obj2 is a hole, calculate the distance and subtract the hole radius.
    else if (obj2->type == PHYLIB_HOLE) {
        phylib_coord coord_difference = phylib_sub(obj1->obj.rolling_ball.pos, obj2->obj.hole.pos);
        return phylib_length(coord_difference) - PHYLIB_HOLE_RADIUS;
    }

    // if obj2 is a cushion, calculate the distance between them and subtract the ball radius.
    else if (obj2->type == PHYLIB_HCUSHION) {
        return fabs(obj1->obj.rolling_ball.pos.y - obj2->obj.hcushion.y) - PHYLIB_BALL_RADIUS;
    } else if (obj2->type == PHYLIB_VCUSHION) {
        return fabs(obj1->obj.rolling_ball.pos.x - obj2->obj.vcushion.x) - PHYLIB_BALL_RADIUS;
    }

    // if obj2 is not a valid type, return -1.0
    return -1.0;
}

/*This function checks if theere is an object in the array of objects in the table, at a given index. */
int phylib_is_object(phylib_table *table, int index) {
    if (index < 0 || index >= PHYLIB_MAX_OBJECTS) {
        return 0;
    }
    if (table == NULL || table->object[index] == NULL) {
        return 0;
    }
    return 1;
}


// Functions for ball movement

/*This function updates the velocity and position of new using the time variable. */
void phylib_roll(phylib_object *new, phylib_object *old, double time) {
    if (old == NULL || new == NULL) {
        return;
    }

    // This function only works if both objects are rolling balls
    if (new->type == PHYLIB_ROLLING_BALL && old->type == PHYLIB_ROLLING_BALL) {
        double xpos = old->obj.rolling_ball.pos.x + old->obj.rolling_ball.vel.x * time + 0.5 * old->obj.rolling_ball.acc.x * time * time;
        double ypos = old->obj.rolling_ball.pos.y + old->obj.rolling_ball.vel.y * time + 0.5 * old->obj.rolling_ball.acc.y * time * time;
        double xvel = old->obj.rolling_ball.vel.x + old->obj.rolling_ball.acc.x * time;
        double yvel = old->obj.rolling_ball.vel.y + old->obj.rolling_ball.acc.y * time;
        new->obj.rolling_ball.pos.x = xpos;
        new->obj.rolling_ball.pos.y = ypos;
        new->obj.rolling_ball.vel.x = xvel;
        new->obj.rolling_ball.vel.y = yvel;
        new->obj.rolling_ball.acc.x = old->obj.rolling_ball.acc.x;
        new->obj.rolling_ball.acc.y = old->obj.rolling_ball.acc.y;

        // if either velocity changes sign, set that velocity and that acceleration both to zero
        if (old->obj.rolling_ball.vel.x * xvel <= 0) {
            new->obj.rolling_ball.vel.x = 0;
            new->obj.rolling_ball.acc.x = 0;
        }
        if (old->obj.rolling_ball.vel.y * yvel <= 0) {
            new->obj.rolling_ball.vel.y = 0;
            new->obj.rolling_ball.acc.y = 0;
        }
    }
}

/*This function checks if the speed is less than PHYLIB_SIM_RATE and changes it to a
    still ball if it is. */
unsigned char phylib_stopped(phylib_object *object) {
    if (object == NULL) {
        return 0;
    }

    if (phylib_length(object->obj.rolling_ball.vel) < PHYLIB_SIM_RATE) {
        unsigned char number = object->obj.rolling_ball.number;
        phylib_coord pos = object->obj.rolling_ball.pos;
        object->type = PHYLIB_STILL_BALL;
        object->obj.still_ball.number = number;
        object->obj.rolling_ball.pos = pos;
        return 1; // the ball was changed
    }
    return 0; // the ball was not changed
}

/*This function simulates two objects bouncing off of each other. The way the velocity and 
    acceleration change from the collision depend on the type of object b. Assume a is a 
    rolling ball. */
void phylib_bounce(phylib_object **a, phylib_object **b) {
    if (a == NULL || *a == NULL || b == NULL || *b == NULL) {
        return;
    }

    switch ((*b)->type)
    {
        // if b is an hcushion the y velocity and the y acceleration of a are negated
        case PHYLIB_HCUSHION:
        (*a)->obj.rolling_ball.vel.y = -1 * (*a)->obj.rolling_ball.vel.y;
        (*a)->obj.rolling_ball.acc.y = -1 * (*a)->obj.rolling_ball.acc.y;
        break;

        // if b is a vcushion the x velocity and the x acceleration of a are negated
        case PHYLIB_VCUSHION:
        (*a)->obj.rolling_ball.vel.x = -1 * (*a)->obj.rolling_ball.vel.x;
        (*a)->obj.rolling_ball.acc.x = -1 * (*a)->obj.rolling_ball.acc.x;
        break;

        // if b is a hole we free the memory of a as this represents a going into the hole
        case PHYLIB_HOLE:
        free(*a);
        *a = NULL;
        break;

        // if b is a still ball, turn it into a rolling ball and proceed to the next case
        case PHYLIB_STILL_BALL:
        (*b)->type = PHYLIB_ROLLING_BALL;
        (*b)->obj.rolling_ball.vel = phylib_new_coord(0, 0);
        (*b)->obj.rolling_ball.acc = phylib_new_coord(0, 0);

        // if b is a rolling ball, we have to find some intermediate values in order to get the
        // new velocities and accelerations of the balls.
        default: ;
        // first we need the relative position of b and a (b - a) which will be called r_ab
        phylib_coord r_ab = phylib_sub((*a)->obj.rolling_ball.pos, (*b)->obj.rolling_ball.pos);
        // next we need the relative velocity which we call v_rel
        phylib_coord v_rel = phylib_sub((*a)->obj.rolling_ball.vel, (*b)->obj.rolling_ball.vel);
        // next we divide the x and y components of r_ab by the length of r_ab, for a normal vector n
        phylib_coord n = phylib_new_coord(r_ab.x / phylib_length(r_ab), r_ab.y / phylib_length(r_ab));
        // next we calculate the dot product of v_rel and n and call that v_rel_n
        double v_rel_n = phylib_dot_product(v_rel, n);
        // update the x velocity of ball a by subtracting v_rel_n multiplied by the x component of
        // vector n
        (*a)->obj.rolling_ball.vel.x = (*a)->obj.rolling_ball.vel.x - v_rel_n * n.x;
        // now do the same thing for the y velocity (subtract v_rel_n times the y component)
        (*a)->obj.rolling_ball.vel.y = (*a)->obj.rolling_ball.vel.y - v_rel_n * n.y;
        // update the x and y velocities of b by adding the product of v_rel_n and the componenets of n
        (*b)->obj.rolling_ball.vel.x = (*b)->obj.rolling_ball.vel.x + v_rel_n * n.x;
        (*b)->obj.rolling_ball.vel.y = (*b)->obj.rolling_ball.vel.y + v_rel_n * n.y;
        // compute the speeds of a and b by the lengths of their velocities 
        // if the speed for either is greater than PHYLIB_VEL_EPSILON set the acceleration of the ball
        // to the negative velocity divided by the speed multiplied by PHYLIB_DRAG
        if (phylib_length((*a)->obj.rolling_ball.vel) > PHYLIB_VEL_EPSILON) {
            (*a)->obj.rolling_ball.acc.x = (-1 * (*a)->obj.rolling_ball.vel.x) / phylib_length((*a)->obj.rolling_ball.vel) * PHYLIB_DRAG;
            (*a)->obj.rolling_ball.acc.y = (-1 * (*a)->obj.rolling_ball.vel.y) / phylib_length((*a)->obj.rolling_ball.vel) * PHYLIB_DRAG;
        }
        if (phylib_length((*b)->obj.rolling_ball.vel) > PHYLIB_VEL_EPSILON) {
            (*b)->obj.rolling_ball.acc.x = (-1 * (*b)->obj.rolling_ball.vel.x) / phylib_length((*b)->obj.rolling_ball.vel) * PHYLIB_DRAG;
            (*b)->obj.rolling_ball.acc.y = (-1 * (*b)->obj.rolling_ball.vel.y) / phylib_length((*b)->obj.rolling_ball.vel) * PHYLIB_DRAG;
        }
    }
}

/*This function calculates the number of rolling balls remaining on the table. */
unsigned char phylib_rolling(phylib_table *t) {
    if (t == NULL) {
        return 0;
    }

    unsigned char num_rolling_balls = 0;
    for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {
        if (phylib_is_object(t, i) && t->object[i]->type == PHYLIB_ROLLING_BALL) {
            num_rolling_balls++;
        }
    }
    return num_rolling_balls;
}

/*This function returns a segment of pool shots. If there are no rolling balls we return null.
    Otherwise we need to make a copy of the table and then perform some moves over some period
    of time. */
phylib_table *phylib_segment(phylib_table *table) {
    if (table == NULL || phylib_rolling(table) == 0) {
        return NULL;
    }

    // make a copy of the table
    phylib_table *copy_table = phylib_copy_table(table);
    // after each time of PHYLIB_SIM_RATE, roll all rolling balls until either...
    //  1. PHYLIB_MAX_TIME is reached
    //  2. if the distance between a rolling ball and another object is less than 0.0
    //  3. A rolling ball has stopped
    for (float i = PHYLIB_SIM_RATE; i <= PHYLIB_MAX_TIME; i += PHYLIB_SIM_RATE) {
        copy_table->time += PHYLIB_SIM_RATE;
        for (int j = 0; j < PHYLIB_MAX_OBJECTS; j++) {
            if (phylib_is_object(copy_table, j) && copy_table->object[j]->type == PHYLIB_ROLLING_BALL) {
                phylib_object *new_ball;
                phylib_copy_object(&new_ball, &copy_table->object[j]);
                phylib_roll(new_ball, copy_table->object[j], PHYLIB_SIM_RATE);
                free (copy_table->object[j]);
                copy_table->object[j] = new_ball;
            }
        }
        for (int j = 0; j < PHYLIB_MAX_OBJECTS; j++) {
            if (phylib_is_object(copy_table, j) && copy_table->object[j]->type == PHYLIB_ROLLING_BALL) {
                // check if the ball has stopped rolling
                if (phylib_stopped(copy_table->object[j])) {
                    return copy_table;
                }
                // check if the ball has collided with another object
                for (int k = 0; k < PHYLIB_MAX_OBJECTS; k++) {
                    if (j != k) {
                        if (phylib_is_object(copy_table, k) && phylib_distance(copy_table->object[j], copy_table->object[k]) < 0.0) {
                            // call phylib_bounce and then return the table
                            phylib_bounce(&(copy_table->object[j]), &(copy_table->object[k]));
                            return copy_table;
                        }
                    }
                }
            }
        }
    }

    return copy_table;
}


// String function

/*This function returns a string representation of an object. */
char *phylib_object_string( phylib_object *object )
{
    static char string[80];

    if (object==NULL)
    {
        snprintf( string, 80, "NULL;" );
        return string;
    }
    
    switch (object->type)
    {
        case PHYLIB_STILL_BALL:
            snprintf( string, 80,
                "STILL_BALL (%d,%6.1lf,%6.1lf)",
                object->obj.still_ball.number,
                object->obj.still_ball.pos.x,
                object->obj.still_ball.pos.y );
            break;
        case PHYLIB_ROLLING_BALL:
            snprintf( string, 80,
                "ROLLING_BALL (%d,%6.1lf,%6.1lf,%6.1lf,%6.1lf,%6.1lf,%6.1lf)",
                object->obj.rolling_ball.number,
                object->obj.rolling_ball.pos.x,
                object->obj.rolling_ball.pos.y,
                object->obj.rolling_ball.vel.x,
                object->obj.rolling_ball.vel.y,
                object->obj.rolling_ball.acc.x,
                object->obj.rolling_ball.acc.y );
            break;
        case PHYLIB_HOLE:
            snprintf( string, 80,
                "HOLE (%6.1lf,%6.1lf)",
                object->obj.hole.pos.x,
                object->obj.hole.pos.y );
            break;
        case PHYLIB_HCUSHION:
            snprintf( string, 80,
                "HCUSHION (%6.1lf)",
                object->obj.hcushion.y );
            break;
        case PHYLIB_VCUSHION:
            snprintf( string, 80,
                "VCUSHION (%6.1lf)",
                object->obj.vcushion.x );
            break;
    }
    return string;
}
