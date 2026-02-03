from urllib import response
from urllib import request

from myapp.dice import roll_dice

def guess_number(num):
    result = roll_dice()
    if result == num:
        return "You won!"
    else:
        return "You lost!"


def get_ip():
    respose = request.get(" http://httpbin.org/ip")
    if respose.status_code == 200:
        return response.json().get("origin")
