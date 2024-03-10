# Stock Percept - Group 40
# CS261 - Software Engineering

The primary goal of our project was to design and develop a system that allows a user to monitor and predict the public perception of companies in response to news released about them. Fetched and managed financial data and news articles for stocks listed on the S&P 500 index. Utilising the Alpha Vantage API allowed the system to use these news articles to judge how stock prices would rise or fall based on public perception, and to guide the development of our project.

The main features of the project are:
1. Stock data tracking
2. Stock news
3. Next-day stock prediction
4. News sentiment analysis
5. Follow and unfollow companies
6. Recommender system of companies

## Installation
git clone https://github.com/CS261-Group-40/CS261-Group-Project.git

The Alpha Vantage API used in this project is: I1ZPGZT3TBFALW8H

## Usage
Ensure that python3 is at least v3.9

```bash
pip3 install aiohttp
pip3 install asyncio
pip3 install customtkinter
pip3 install hashlib
pip3 install json
pip3 install matplotlib
pip3 install mplfinance
pip3 install news
pip3 install newspaper3k
pip3 install nltk
pip3 install numpy
pip3 install pandas
pip3 install pathlib
pip3 install plyer
pip3 install os
pip3 install random
pip3 install re
pip3 install requests
pip3 install scipy
pip3 install sklearn
pip3 install threading
pip3 install time
pip3 install tkinter
pip3 install unittest # for unit testing
pip3 install webbrowser
```

To run the code, run the following: 
- For Windows:
```bash
pythonw.exe Main.py
```
- For MacOS and Linux:
```bash
python3 Main.py &
```

To run the self contained executable (Stock Percept app), just run it individually

## Composition
The project is composed of 3 main folders which represent the Model View Controller (MVC) architecture:
- Models: contains all the files needed to implement and run the models, such as the company data, news, sentiment analysis...
- Views: contains all the files needed to implement and run the views, such as the following, register, stock...
- Controllers: contains all the files needed to implement and run the controllers, such as the login, notifications, stock...

Then there is also a folder dedicated to the prediction model and one for the news.

Finally, there is the ```Main.py``` file that, as previously mentioned, is the one that has to be run to see the app.

There are also different ```.json``` files that contain stock information such as company data, users, companies followed...  
