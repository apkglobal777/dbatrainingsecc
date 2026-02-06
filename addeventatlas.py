#import the mongodb library
from pymongo import MongoClient

#to establish the cluster connection
client = MongoClient("mongodb+srv://pawansharma548_db_user:Fbtt1SoLcQ9Se4rP@cluster0.27tliqe.mongodb.net/?appName=Cluster0")

#to create the database using client
eventdb = client["eventdb"]

#create add event collection using database
addevent = eventdb["addevent"]

#insert the event using collection
# addevent.insert_one({
#     "eventname":"tedx",
#     "venue":"bareilly",
#     "date":"22 Feb"
# })

#to insert the multiple events
# addevent.insert_many([{
#     "eventname":"invertia",
#     "venue":"bareilly",
#     "date":"21 Feb"
# },
#                       {
#     "eventname":"Bootcamp",
#     "venue":"bareilly",
#     "date":"23 Feb"
# }
                      
#                       ])

#to delete the single event
# addevent.delete_one({"eventname":"tedx"})

#update the single event
# addevent.update_one({'eventname': "invertia"}, {'$set': {'date': '22 feb 2026'}})

#fetch the events
for event in addevent.find():
    print(event)

