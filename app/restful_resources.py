from flask import jsonify, request

from flask_restful import Resource, abort, reqparse

from data import db_session
from data.user_login import UserLogin
from data.user_inputs import UserInputs
from data.user_results import UserResults
from flask_login import current_user


def abort_if_inputs_not_found(user_id):
    """Response for incorrect user id"""
    session = db_session.create_session()
    print('session created')
    # user = session.query(UserLogin).get(user_id)
    user = load_user(user_id)
    print('user created')


    if not user:
        abort(404, message=f"User {user_id} not found")


class InputsResource(Resource):

    def get(self, user_id):
        """this method return all of user inputs in json from database"""
        # abort_if_inputs_not_found(user_id)
        session = db_session.create_session()
        user_inputs = session.query(UserInputs).get(user_id)
        user_results = session.query(UserResults).get(user_id)
        # Personal data removed for privacy
        return jsonify({'user_inputs': {}})


class UpdateUser(Resource):
    """NOT USED NOW
    """

    def post(self):
        """this method post all of user inputs in database"""
        args = parser.parse_args()
        session = db_session.create_session()

        # Personal data handling removed for privacy
        pass

        session.merge(current_user)
        session.commit()

        return jsonify({'success': 'OK'})


class ResultsResource(Resource):
    def get(self, **user_id):
        """this method return same user results(BMI, body type) in json from database"""
        # abort_if_inputs_not_found(user_id)
        session = db_session.create_session()
        user_results = session.query(UserResults).get(user_id)
        return jsonify({'user_results': user_results.to_dict(
            only=(
                'BMI', 'body_type'))})


class UpdateUser(Resource):
    """NOT WORKING
    """

    def post(self, user_id):
        """this method post all of user inputs in database"""
        args = parser.parse_args()
        session = db_session.create_session()
        user = session.query(User).get(user_id)
        # Personal data handling removed for privacy
        pass

        session.merge(user)
        session.commit()
        return jsonify({'success': 'OK'})


"""parser for UpdateUser class"""
parser = reqparse.RequestParser()
# Personal data arguments removed for privacy
# parser.add_argument('height', type=int)
# parser.add_argument('weight', type=int)
# parser.add_argument('age', type=int)
# parser.add_argument('gender', type=bool)
# parser.add_argument('activity', type=int)
# parser.add_argument('wrists', type=int)
# parser.add_argument('waist', type=int)
# parser.add_argument('hip', type=int)
# parser.add_argument('neck', type=int)
