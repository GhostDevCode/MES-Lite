import time
from web.main import flask_run
import database.DatabaseConnector as DatabaseConnector

def main():

    database = DatabaseConnector.databaseConnect()

    flask_run()




if __name__ == '__main__':
    start = time.strftime("%D %T", time.localtime(time.time()))
    print("Start time: ", start)
    print("Starting MES-Lite")
    main()
    end = time.strftime("%D %T", time.localtime(time.time()))
    print("End Time:    " + end)