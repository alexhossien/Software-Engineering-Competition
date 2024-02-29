The system is split into 3 different sections as we discussed in the planning and design

All UI designs go in the view folder, they are created with customTkinter(Which is really similar to normal tkinter)
Each one can be created using the original login as a guide, so it should be very simple. No commands or functions are dealt with in this file, and buttons dont yet have commands assigned

For each new screen, we create a controller. This will be initialized by passing in its corresponding model and view into the __init__ definition.
We use a bindEvents function to bind actions to the different parts of the UI which we didnt give functions originally. 
Finally, we create prepare functions to be performed here, by collecting data from the view and passing it into the corresponding model.

For each view we create a model. This model is initialized with the variables it needs to function(in the case of login, a check to see if the user is currently logged in). The actual functions that are being performed on a specific view are defined and performed in these models
See the loginAuth model for example.

Each model has the viewedmodel passed into it. This defines how functions are actually performed. Basically each event(e.g login check) is passed into a dictionary of event listeners, which contain an event name and its corresponding function.
When an event happens(e.g login button being pressed), the event is called by the model, which then performs each function in its dictionary field one by one. This is why data is passed in as a dictionary.

So for reference: 
We create a view first, without any functions.
We then create a controller for that view, which binds functions to the different UI items, and collects any data from the view. It then passes that data to the model.
We then create a model, which performs the actual functions that are expected when that specific event is called. 
To finish off, we need to add the view to the Main view file, using the addFrame function. We need to create any event listeners for the view in the main controller file(as well as initialize the controller itself)
We need to also initialize the new model, in the main Model File.

Its a lot of effort to learn, but it does make managing a system with many differnt windows and functions very easy.

This currently initializes all of the different frames at once and places them atop eachother, this will be changed in the future if it causes performance issues(we can just blame the fact that its a prototype.)

Run the outer Main.py to start the system