Files in this directory are models which basically do the backend work. 
loginAuth.py file
Overview of loginAuth - a class for login authentication. it extends from viewed moel class which enables functions like loading user login deatails from JSON file using their email and passwoed and hashing their passwords using salt to increase security 
Password hashing - uses SHA-256 algorithm to hash passwords and also use a unique salt for each user which imrpves security. 

RegAuth file 
a python class for creating new user and authtication. Also extends from voewed model and fuctionalities such as user data loading and saving, account creation and handling password using hashing and salting. Inorder for a password to be valid it has to be a minimum of 8 characters, at least one uppercase and at least one lower case. The password validation was done using regular expressions. 