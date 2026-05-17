import pandas as pd
from datetime import datetime 
from datetime import timedelta

fail_dict = {}
all_dict = {}
with open('huge_logs.log','r') as f:
    for line in f:
        if 'FAILED' in line or 'SUCCESS' in line:
            temp = line.split()
            if temp[4] not in all_dict:
                    all_dict[temp[4]] = []
            all_dict[temp[4]].append({'time':datetime.strptime(temp[0],'%H:%M'), 'user':temp[5], 'location':temp[6]})
            
            if 'FAILED' in line:
                if temp[4] not in fail_dict:
                    fail_dict[temp[4]] = []
                fail_dict[temp[4]].append({'time':datetime.strptime(temp[0],'%H:%M'), 'user':temp[5], 'location':temp[6]})

def check_bruteforce():
    ip_dict = {}
    count_dict = {}

    for ip,content in fail_dict.items():
        count_dict[ip] = len(content)

    for ip,count in count_dict.items():
        if count > 5:
            if ip not in ip_dict:
                ip_dict[ip] = "Multiple Failed Login"
    
    return ip_dict
            


def check_bot():

    flag = 0
    for ip,content in fail_dict.items():
        content.sort(key=lambda x: x['time'])
        for i in range(0,len(content)-1):
                for j in range(i+1,len(content)):
                    if(content[j]['time']-content[i]['time']) <= timedelta(minutes=1):
                        flag += 1
                    else:
                        break

        if flag>1:
            print(f"{ip} {flag} times")
        
        flag = 0

def check_bot_v2():
    
    ip_dict = {}
    for ip, content in fail_dict.items():
        
        content.sort(key=lambda x: x['time'])
        
        i = 0
        for j in range(len(content)):
            while content[j]['time'] - content[i]['time'] > timedelta(minutes=1):
                i += 1
            window_size = j - i + 1
            
            if window_size >= 3: 
                if ip not in ip_dict:
                    ip_dict[ip] = "Bot Attack"
                break

    return ip_dict

def check_unusualtime():

    ip_dict = {}
    start_time = datetime.strptime('23:00','%H:%M')
    end_time = datetime.strptime('06:00','%H:%M')
    for ip,content in all_dict.items():
        for log in content:
            if(log['time'] > start_time or log['time'] < end_time):

                if ip not in ip_dict:
                    ip_dict[ip] = "Unusual Login Time"

    return ip_dict

def check_unusualtravel():

    ip_dict = {}
    for ip,content in all_dict.items():
        for i in range(0,len(content)-1):
            j = i+1
            if(content[i]['location'] != content[j]['location']):
                if ip not in ip_dict:
                    ip_dict[ip] = "Unusual Travel"

    return ip_dict


def check_unusualcredentials():

    ip_dict = {}
    for ip,content in all_dict.items():
        for i in range(len(content)-1):
            j = i+1
            if(content[i]['user'] != content[j]['user']):

                #print(f"{ip} logged in from {content[i]['user']} and {content[j]['user']}")
                if ip not in ip_dict:
                    ip_dict[ip] = "Unusual Credentials"

    return ip_dict

all_results = [check_bruteforce(), check_bot_v2(), check_unusualtime(), check_unusualtravel(), check_unusualcredentials()]

rows = []

for result in all_results:
    for ip, reason in result.items():
        rows.append({"ip": ip, "reason": reason})

df = pd.DataFrame(rows)

df.to_excel('Blocklist.xlsx')

print("dfd")