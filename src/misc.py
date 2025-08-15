import time

import requests
import json
from datetime import datetime

HEADER = {"x-csrf-token": "WV9cglPe1Ujlkks6jcvjBZiLw4u0KZLFM2uT8ZV0",
          "x-requested-with": "XMLHttpRequest"}
COOKIES = {"XSRF-TOKEN":
               "eyJpdiI6IjgzMWo5bFwvRjF2VW1TZkFuY3ptMzVBPT0iLCJ2YWx1ZSI6IldNcE1udzd5XC9qXC9mQU1OYU4wSXg0dk9IWjFnUXIxYlRGZkROME5XcWQ5Rmp3dnBiNVdlOTFjWmpGVlIzM2pnXC94NWhlYUR3YWYwU1RBeXFNbEpQdmF1TlhtK1NwMDRWODNOWTBpK05pSTNcL1AyQk41M3pVRXViaVdKYlhwc2FDNyIsIm1hYyI6IjU1MzdlMDY2YTJjMzEwZmZmYTE1ZGRkNTc5NWJhODBhM2M5NDRhMTc5OWRiMjQ1ZDA0ZTllZGUyYjcwOTY5ZmQifQ",
           "sd_session":
               "eyJpdiI6Ik5YSnVhSVRZdG9aUmxVdW5XeERkRGc9PSIsInZhbHVlIjoiQklsYnZnQWF3ejE2N0tsTlZCSDVqR0s5TkxleW85d1NSeUJ4R2UwdWxZaGxiXC9DdWt1ZndIQlZCNzF6T1BhVmxnYmVMb1NkYlNhNVJXQ0xKTDRDSlFyc3FFVVoxa0NzZFwvVE9rTFhQWlgrdWxOemJacUlFbmJheE1RNFA2VThZSiIsIm1hYyI6ImM3MTNkODJjODFkNDFlNDUxZGUwZjQ5ZjFlMTI4N2ZhMzM4YjE2ZDY3MmYwMzcxOTJiOTExYjQ1OGU2ZmE1OGQifQ"}
HEADER_1 = {"x-csrf-token": "9Md0VlMzryZ1nuU219a59ppbi3bdYZ2wWCDOdkLV",
            "x-requested-with": "XMLHttpRequest"}
COOKIES_1 = {"XSRF-TOKEN":
                 "eyJpdiI6IkhyNEE3VHkzNVByOENGWTk3QUFHZXc9PSIsInZhbHVlIjoiRXdJbjRcLzBpVm5TUVF6NisxZm1qU21sVk1cL251bE5LajZSc3MxQkFQNmhPTVhnQnBXa3BCVWl0M1ZURHB5NGlcL2tjeUdFXC9lUUZVR2xrd3pleGlSSG82SFlteitsSDFMZFNFVWRBZVFRVUhrNGtlTURrVDFocEQ0dmw4K1BWN0ZvIiwibWFjIjoiOTNlZGUwMWYzMTVhYTc4MTI2ZTM2OTU5ODAyYTc1Y2UzMjRlMzQyMjA1MjIyNjAzNDM1OTdlMDE4NGM1YWM4NyJ9",
             "sd_session":
                 "eyJpdiI6IkhDV0ozbFdhOFIwQldLYU1kczcrQnc9PSIsInZhbHVlIjoiek84blwvRzRuQlpjN0trVEc5TVB3aSt0T2RcL3RUeElHSENhSGdROFpaUHgxdWxNeUo0V0xQZEJSWTNvZVBzb0Z1N3JuYjdMbTVhZ0FNRjFDTFdNY25MbE5ZaDU4d250VldhUUlWK1FTXC9YWWIxR1gzKzVCQWxsRmJlaWNwNk83U3giLCJtYWMiOiI0OTA3Y2FkYTczNWZjYzU1ZWViOGExNDQxM2ZiZWVlMmYxOGIxMTUwMWQ0YWJkODA0YTU1YmVlN2Q0ZWJkZDhkIn0"}

JSON_DATA = {'HEADER': HEADER, 'COOKIES': COOKIES, 'HEADER_1': HEADER_1, 'COOKIES_1': COOKIES_1}

PAYLOAD = {
    "courseid": 182070,
    "documentPage": "false",
    "feedtype": "course",
    "postAnonymous": "true",
    "postAnonymousType": 0,
    "questionId": 1903125,
    "text": "Ja, ich auch!",
    "files": []
}


def post_answer(session, debug=False, timer=False):
    answer_id = 0
    start_time = datetime.now()
    response = session.post('https://www.studydrive.net/post/course/answer', json=PAYLOAD)
    if response.status_code == 200:
        response = response.json()
        if debug:
            print(response)
        answer_id = response['id']
        time_passed = datetime.now() - start_time
        if timer:
            print("Posting took: " + str(time_passed.total_seconds()) + " seconds.")
    return answer_id


def measure_time(func, session):
    start_time = datetime.now()
    func(session)
    time_passed = start_time - datetime.now()
    print("This operation took: " + str(time_passed.total_seconds()))


def like_answer(session, answer_id, debug=False, timer=False):
    start_time = datetime.now()
    response = session.post(f'https://www.studydrive.net/post/course/answer/{answer_id}/upvote')
    response = response.json()
    if debug:
        print(response)
    time_passed = datetime.now() - start_time
    if timer:
        print("Liking took: " + str(time_passed.total_seconds()) + " seconds.")


def save_to_json(json_data):
    with open('json_data.json', 'w') as outfile:
        json_string = json.dumps(json_data)
        json.dump(json_string, outfile, indent=4)


def farm_karma(karma, debug=False, timer=False, variant=False):
    start_time = datetime.now()
    executed_requests = 0
    counter = 0
    requests_to_execute = karma / 10
    while executed_requests < requests_to_execute:
        post_id = post_answer(posting_session, timer=False)
        like_answer(liking_session, post_id)
        executed_requests += 1
        counter += 1
        seconds_passed = (datetime.now() - start_time).total_seconds()
        if debug:
            print("Farming " + str(executed_requests * 10 / seconds_passed * 60)[:6] + " karma per minute | "
                                                                                       "requests per minute / 10")
        if not variant and counter > 50:
            delete_old_question()
            new_question()
            counter = 0
        if variant and executed_requests * 10 / seconds_passed * 60 < 800:
            delete_old_question()
            new_question()
            time.sleep(30)
    time_passed = datetime.now() - start_time
    if timer:
        print("Farming " + str(karma) + " karma took " + str(time_passed.total_seconds()) + " seconds.")


def delete_old_question():
    posting_session.delete(f"https://www.studydrive.net/post/course/question/{PAYLOAD['questionId']}")


def new_question():
    global posting_session
    global liking_session
    posting_session = requests.Session()
    posting_session.headers.update(data['HEADER'])
    posting_session.cookies.update(data['COOKIES'])

    liking_session = requests.Session()
    liking_session.headers.update(data['HEADER_1'])
    liking_session.cookies.update(data['COOKIES_1'])
    response = posting_session.post("https://www.studydrive.net/post/course/question", data={
                "text": "Hat noch jemand nächstes Semester die Technologievorlesung belegt?",
                "postAnonymous": True,
                "vue": True,
                "courseid": 182070
                })
    response_json = response.json()
    update_payload(response_json["postDetails"]["id"], debug=True)


def update_payload(new_id, debug=False):
    global PAYLOAD
    PAYLOAD['questionId'] = new_id
    if debug:
        print("Updated questionId to " + str(new_id))


save_to_json(JSON_DATA)
with open('json_data.json') as json_file:
    # Extract JSON String
    data = json.load(json_file)
    # Convert String to JSON
    data = json.loads(data)

    posting_session = requests.Session()
    posting_session.headers.update(data['HEADER'])
    posting_session.cookies.update(data['COOKIES'])

    liking_session = requests.Session()
    liking_session.headers.update(data['HEADER_1'])
    liking_session.cookies.update(data['COOKIES_1'])

if __name__ == '__main__':
    payload = {
        'grant_type': 'password',
        'client_id': 7,
        'client_secret': '5kRzHwEp6Vevwzr2WUewrJQLJB2sIKM5U4Zy4iAz',
        'password': '9F7iWS5NK6Vidzr',
        'username': 'noahjlatzel.dev@gmail.com'}
    response = requests.post("https://api.studydrive.net/oauth/token", data=payload)
    response_json = response.json()
    print(response_json['access_token'])
    response = requests.post("https://api.studydrive.net/api/app/v1/document/questions/778849/create",
                             data={'is_anonymous': False, 'text': 'Ich bin zurueck.', 'multi_vote': False},
                             headers={'authorization':'Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiI3IiwianRpIjoiMmRiODhiN2RlMWM0ZDI1ZDI3ZWIxYmY3NjJlYmVjMTQxMDAyMWRjMTM0YzUxMDFkY2M4ZjQzZmQ0ZDAxYjYwNTc2NjZjYmZhOGRlZjUzZTkiLCJpYXQiOjE2NDk2MDYwOTguMTQzMTQ2LCJuYmYiOjE2NDk2MDYwOTguMTQzMTQ4LCJleHAiOjE2NTQ3OTAwOTguMTMwNDQ5LCJzdWIiOiIxOTQxODc0Iiwic2NvcGVzIjpbXX0.SzNOvFEK178_8SatxevIZR-ihKlIR5vWv3JtvTpzaYmRFvVmTuixiyW6szT8Y6ocLVrX69cdu60_Rl1MG6DaSWF1ImiXzTBnYTUZWwUoITnkVbTkJpN-IPfw-W9nC_wVBVyGKBQcbVFot2SK9t7Oh2c4nWohIiHq0oe_ZNUDYCmt-sfKv0QrhRs9sNOEqYI4R_5D51124CX1xS9Ma72mGIRZi0e76dH6LdeyJCIeRWwrREC6kM5VvZkr_84tVE74JrFmzXjUgQKVb23OKoHcCSAKLaAkzMOOX3IHi3lemUOlklQvxxXg_4ZRL1FzwV4gRLy6r7lNwNfI77YFYAqO4EFPz7eST38lRrO941jiJTzRR1mY7vIAw-OhMmsvm45PlhGlTc-fOvq57NbKf6SoRJ0K_9sjT8Sg_lfC8x4myFNVGHs_8h0Fy_jXWP_YL3SJFxJMLtq9P4bsCfXk2QVvhtFRr3FjK1Gq0TAHocPMZI6rdNlU2ch7vE5ZWzzdtgLNvEJgDrSQPrSB1y7k-HA4RdU4EIuX4vnTiMiqm-ebTVtQ36Soiy9RHF-JOq7SBQ6_fHOkCf5HN2N6r4Fu8EVRpH02dpYMmCH8vBFsUoJBy2KOMiP0MtLpbOIpkGDmFzwoia0Q7F0EOoktUjokSBeMeFvLUa885NCW8lPIHbEYF_Q'})
    print(response.json())
    # new_question()
    # farm_karma(1000000, timer=True, debug=True, variant=False)
