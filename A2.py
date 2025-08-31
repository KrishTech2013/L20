import random
import time
def GetRandomDate(StartDate,EndDate):
    print(f"printing random date between {StartDate} and {EndDate}")
    RandomGenerator = random.random()
    DateFormate = "%m/%d/%Y"
    StartTime = time.mktime(time.strptime(StartDate,DateFormate))
    EndTime = time.mktime(time.strptime(EndDate,DateFormate))
    randomtime = StartTime+RandomGenerator*(EndTime-StartTime)
    RandomDate = time.strftime(DateFormate,time.localtime(randomtime))
    return RandomDate
print(GetRandomDate('1/1/2016','12/31/2017'))