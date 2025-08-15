import requests


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.auth_token = None
        self.post_header = {}

    # Login for the user
    def login(self):
        try:
            login_payload = {
                'grant_type': 'password',
                'client_id': 7,
                'client_secret': '5kRzHwEp6Vevwzr2WUewrJQLJB2sIKM5U4Zy4iAz',
                'password': self.password,
                'username': self.username}
            response = requests.post("https://api.studydrive.net/oauth/token", data=login_payload)
            response_json = response.json()
            self.auth_token = response_json['access_token']
            self.post_header = {
                'accept-language': 'en_US',
                'x-sd-platform': 'Android',
                'x-sd-build': '564',
                'authorization': 'Bearer {}'.format(self.auth_token),
                'content-length': '0',
                'accept-encoding': 'gzip',
                'user-agent': 'okhttp/4.7.2'
            }
        except:
            pass

    # Posts an answer to the specified question in a group.
    def post_answer_group(self, question_id, text):
        try:
            init_url = "https://api.studydrive.net/api/app/v1/group/questions/{}/answers/init".format(question_id)
            response = requests.post(init_url, headers=self.post_header)
            response_json = response.json()
            answer_id = response_json['answer_id']
            post_answer_url = 'https://api.studydrive.net/api/app/v1/group/answers/{}/create'.format(answer_id)
            post_data = {
                'is_anonymous': 'true',
                'text': text
            }
            response = requests.post(post_answer_url, headers=self.post_header, data=post_data)
            response_json = response.json()
            print(response_json['id'])
        except:
            print('The given questionID is not valid.')

    # Posts an answer to the specified question in a course.
    def post_answer_course(self, question_id, text):
        try:
            init_url = "https://api.studydrive.net/api/app/v1/course/questions/{}/answers/init".format(question_id)
            response = requests.post(init_url, headers=self.post_header)
            response_json = response.json()
            answer_id = response_json['answer_id']
            post_answer_url = 'https://api.studydrive.net/api/app/v1/course/answers/{}/create'.format(answer_id)
            post_data = {
                'is_anonymous': 'true',
                'text': text
            }
            response = requests.post(post_answer_url, headers=self.post_header, data=post_data)
            response_json = response.json()
            print(response_json['id'])
        except:
            print('The given questionID is not valid.')

    # Posts a question in a sepcified course.
    def post_question_course(self, course_id, text):
        try:
            init_url = 'https://api.studydrive.net/api/app/v1/course/questions/init'
            init_data = {
                'course_id': course_id,
            }
            response = requests.post(init_url, headers=self.post_header, data=init_data)
            response_json = response.json()
            question_id = response_json['question_id']
            post_question_url = 'https://api.studydrive.net/api/app/v1/course/questions/{}/create'.format(question_id)
            question_data = {
                'is_anonymous': 'true',
                'text': text
            }
            response = requests.post(post_question_url, headers=self.post_header, data=question_data)
            response_json = response.json()
            print(response_json['data']['id'])
        except:
            print('The given course_id is not valid.')

    # Posts a question in a sepcified group.
    def post_question_group(self, group_id, text):
        try:
            init_url = 'https://api.studydrive.net/api/app/v1/group/questions/init'
            init_data = {
                'group_id': group_id,
            }
            response = requests.post(init_url, headers=self.post_header, data=init_data)
            response_json = response.json()
            question_id = response_json['question_id']
            post_question_url = 'https://api.studydrive.net/api/app/v1/group/questions/{}/create'.format(
                question_id)
            question_data = {
                'is_anonymous': 'true',
                'text': text
            }
            response = requests.post(post_question_url, headers=self.post_header, data=question_data)
            response_json = response.json()
            print(response_json['data']['id'])
        except:
            print('The given group_id is not valid.')

    # Upvotes a question.
    def upvote_question(self, question_id, mode):
        try:
            upvote_url = 'https://api.studydrive.net/api/app/v1/questions/upvote'
            upvote_data = {
                'question_id': question_id,
                'question_type': mode
            }
            response = requests.post(upvote_url, headers=self.post_header, data=upvote_data)
            response_json = response.json()
            if not response_json['uservote']:
                self.upvote_question(question_id, mode)
        except:
            print('The given question_id is not valid.')


if __name__ == '__main__':
    user = User('noahjlatzel.dev@googlemail.com', '9F7iWS5NK6Vidzr')
    user.login()
    # user.post_answer_group(975411, "test")
    # user.post_question_group(1637, "test")
    user.upvote_question(972419, 'group')
