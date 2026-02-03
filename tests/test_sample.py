import os
import sys
from datetime import datetime

import pytest

from myapp.sample import validate_age
from myapp.sample import add
from myapp.sample2 import Student
from myapp.sample import save_dict

def test_validate_age_validage():
    validate_age(10)

def test_validate_age_invalidage():
 with pytest.raises(ValueError, match='Age must be greater than 0'):
    validate_age(-1)

# Pytest Markers
@pytest.mark.skip(reason="Not implemented") #used to skip a test
def test_add_num():
    assert add(1,2) == 3

@pytest.mark.skipif(True, reason="Not implemented") # Used to skip a test with some condition is met
def test_add_string():
    assert add("a","b") =="ab"

@pytest.mark.xfail(sys.platform =="win32", reason = "dont run on Windows") # You know when a unit tests throws exception
def test_add_list():
    assert add([1], [2]) == [1,2]
    raise Exception()

# Using Parameters marker in pytest
@pytest.mark.parametrize("a,b,c", [(1,2,3),("a","b","ab")])
def test_add(a,b,c):
    assert add(a,b) == c

# pytest fixtures - Are used for Set up and Tear down
# Built in pytest fixtures
# here I am using tmpdir and capsys built in fixture

def test_save_dict(tmpdir,capsys):
    filepath = os.path.join(str(tmpdir),"test.txt")
    d = {"a":1,"b":2,"c":3}
    save_dict(d,filepath)
    assert os.path.exists(filepath)
    assert capsys.readouterr().out == "Saved\n"

#Custom fixtures
#dummy_student is the custom fixture defined in conftest
def test_student_get_age(dummy_student):
    dummy_student_age = (datetime.now() - dummy_student.dob).days//365
    assert dummy_student.get_age() ==dummy_student_age

def test_student_get_credits(dummy_student):
    assert dummy_student.get_credits() == 0

def test_student_add_credits(dummy_student):
    dummy_student.add_credits(5)
    assert dummy_student.get_credits() == 5

#make_dummy_student is a fixture factory defined in conftest
def test_student_get_topper(make_dummy_student):
    students =[
        make_dummy_student("Sahana",30),
        make_dummy_student("Satya",30),
        make_dummy_student("Shanaya",31)
    ]

    topper = Student.get_topper(students)
    assert topper == students[2]

@pytest.mark.parametrize("credits,expected",[(19,False),(21,True)])
def test_student_is_eligible_for_degree(make_dummy_student, credits, expected):
    assert Student.is_eligible_for_degree(make_dummy_student("sam",credits)) is expected

#Parameterized fixtures
@pytest.fixture
def test_data(request):
    return Student("sahana", datetime(1993, 2, 17), "coe", request.param)

@pytest.mark.parametrize("test_data,expected",[(19,False),(21,True)],indirect=["test_data"],ids = ["ineligible","eligible"])
def test_is_eligible_for_degree(test_data, expected):
    assert Student.is_eligible_for_degree(test_data) is expected