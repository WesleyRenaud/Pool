var tracking = false; // this variable is used to track whether we are drawing the cue

/* This function is the event handler for when the player clicks on the cue ball. */
function mousedown()
{
  tracking = true;

  /* This event handler draws the cue while the user is holding down the mouse. */
  this.addEventListener('mousemove', (e) => {
    // we only draw the cue from after the user clicks and holds the cue ball, until they let go
    if (tracking) { 
      var cue_ball_pos = $("#cue_ball").position(); // get the position of the cue ball
      var mouse_pos = { x: -1, y: -1 }; // get the position of the mouse
      mouse_pos.x = event.pageX;
      mouse_pos.y = event.pageY;

      x1 = cue_ball_pos.left;
      y1 = cue_ball_pos.top;
      x2 = mouse_pos.x;
      y2 = mouse_pos.y;
      // create an svg tag for the cue to be inserted below the table in the HTML code, and physically on top
      // of the table
      var cue = "<svg width=\"1400\" height=\"900\" preserveAspectRatio=\"xMidYMin\" +\
                      xmlns=\"http://www.w3.org/2000/svg\" xmlns:xlink=\"http://www.w3.org/1999/xlink\" +\
                      id=\"cue\" style=\"position: absolute; left: 0px; top: 0px\">"

      // get the coordinates of the line element and add 5 to the cue ball coordinates to get approximately the
      // middle of the ball
      cue += "<line x1=\"" + (x1 + 5) + "\" y1=\"" + (y1 + 5) + "\" x2=\"" + x2 + "\" y2=\"" + y2 + "\" stroke=\"black\" stroke-width=\"2\" id=\"cue\"></line>";
      cue += "</svg>"
      $( "#cue" ).remove(); // remove the old cue
      $( "#table" ).append( cue ); // add the new one
    }
  });

  // event handler for taking the shot
  this.addEventListener( 'mouseup', take_shot );
}

/* This is the event handler for when the user stops holding down the mouse. Here we perform
   the shot, generating and displaying all of the intermediate frames. */
function take_shot() {
  tracking = false; // don't draw the cue
  this.removeEventListener( 'mouseup', take_shot ); // only ever have one event listener
  var cue_ball_pos = $("#cue_ball").position(); // get the position of the cue ball

  var mouse_pos = { x: -1, y: -1 }; // get the position of the mouse
  mouse_pos.x = event.pageX;
  mouse_pos.y = event.pageY;

  // Get the x and y velocities and use them to calculate the total velocity vector
  var vel_x = cue_ball_pos.left - mouse_pos.x;
  var vel_y = cue_ball_pos.top - mouse_pos.y;
  var length = Math.sqrt( vel_x * vel_x + vel_y * vel_y );

  // once the cue is a certain distance long, growing it no longer increases the velocity of the cue ball
  if (length > 400) { 
    var mult_constant = 400 / length;
    length = 400;
    vel_x = vel_x * mult_constant;
    vel_y = vel_y * mult_constant;
  }
  // grow the velocities accordingly to get reasonable velocities (the multiplicative constant 7 is arbitrary)
  vel_x = vel_x * 7; 
  vel_y = vel_y * 7;

  // send the velocities to the server in a dictionary where we shoot and generate the intermediate tables
  $.post( '/play.html',
    {
      x_velocity: vel_x,
      y_velocity: vel_y
    }
  );

  $.get( '/get_duration', function( data ) { // get the duration/number of frames to animate
    var duration = data;

    // animate the frame by requesting the tables
    for (let index = 0; index < duration; index++) {
      flash_table( index );
    }
  });
}

function flash_table( ) {
  setTimeout( () => { // flash a table every 0.01 seconds
    $.ajax({
      type: 'POST',
      url: '/table.html',
      async:false,
      success: function( data ) {
        $( "#table" ).replaceWith( data );
      }
    });
  }, 10 );
}