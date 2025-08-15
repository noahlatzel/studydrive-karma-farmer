from __future__ import annotations

import time
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import requests


POST_ANSWER_URL = "https://www.studydrive.net/post/course/answer"
LIKE_ANSWER_URL_TMPL = "https://www.studydrive.net/post/course/answer/{answer_id}/upvote"
POST_QUESTION_URL = "https://www.studydrive.net/post/course/question"
DELETE_QUESTION_URL_TMPL = "https://www.studydrive.net/post/course/question/{question_id}"


@dataclass
class Farmer:
    posting_session: requests.Session
    liking_session: requests.Session
    course_id: int
    question_text: str
    question_id: Optional[int] = None

    def ensure_question(self, debug: bool = False) -> int:
        if self.question_id is None:
            self.question_id = self.new_question(debug=debug)
        return self.question_id

    def new_question(self, debug: bool = False) -> int:
        response = self.posting_session.post(
            POST_QUESTION_URL,
            data={
                "text": self.question_text,
                "postAnonymous": True,
                "vue": True,
                "courseid": self.course_id,
            },
        )
        response.raise_for_status()
        response_json = response.json()
        qid = int(response_json["postDetails"]["id"])
        self.question_id = qid
        if debug:
            print(f"[new_question] Created question_id={qid}")
        return qid

    def delete_old_question(self, debug: bool = False) -> None:
        if self.question_id is None:
            return
        url = DELETE_QUESTION_URL_TMPL.format(question_id=self.question_id)
        r = self.posting_session.delete(url)
        if debug:
            print(f"[delete_old_question] status={r.status_code} question_id={self.question_id}")

    def post_answer(self, debug: bool = False, timer: bool = False) -> int:
        if self.question_id is None:
            raise RuntimeError("question_id not set; call ensure_question() first")
        start_time = datetime.now()
        payload = {
            "courseid": self.course_id,
            "documentPage": "false",
            "feedtype": "course",
            "postAnonymous": "true",
            "postAnonymousType": 0,
            "questionId": self.question_id,
            "text": "Ja, ich auch!",
            "files": [],
        }
        response = self.posting_session.post(POST_ANSWER_URL, json=payload)
        response.raise_for_status()
        answer_id = int(response.json().get("id", 0))
        if debug:
            print(f"[post_answer] id={answer_id}")
        if timer:
            print(f"Posting took: {(datetime.now() - start_time).total_seconds()} seconds.")
        return answer_id

    def like_answer(self, answer_id: int, debug: bool = False, timer: bool = False) -> None:
        start_time = datetime.now()
        url = LIKE_ANSWER_URL_TMPL.format(answer_id=answer_id)
        response = self.liking_session.post(url)
        response.raise_for_status()
        if debug:
            print(f"[like_answer] id={answer_id} resp={response.json()}")
        if timer:
            print(f"Liking took: {(datetime.now() - start_time).total_seconds()} seconds.")

    def farm_karma(self, karma: int, debug: bool = False, timer: bool = False, variant: bool = False, progress=None) -> None:
        self.ensure_question(debug=debug)
        start_time = datetime.now()
        executed_requests = 0
        counter = 0
        requests_to_execute = karma / 10.0

        while executed_requests < requests_to_execute:
            post_id = self.post_answer(debug=debug, timer=False)
            self.like_answer(post_id, debug=debug, timer=False)

            executed_requests += 1
            counter += 1

            seconds_passed = (datetime.now() - start_time).total_seconds() or 1.0
            rate_kpm = executed_requests * 10.0 / seconds_passed * 60.0

            if progress is not None:
                progress.set_postfix({"kpm": f"{rate_kpm:0.1f}"}, refresh=True)
                progress.update(1)
            elif debug:
                print(
                    f"Farming {rate_kpm:0.1f} karma/min | requests per minute / 10"
                )

            if not variant and counter > 50:
                self.delete_old_question(debug=debug)
                self.new_question(debug=debug)
                counter = 0
            if variant and rate_kpm < 800.0:
                self.delete_old_question(debug=debug)
                self.new_question(debug=debug)
                time.sleep(30)

        if timer:
            time_passed = (datetime.now() - start_time).total_seconds()
            print(f"Farming {karma} karma took {time_passed} seconds.")

