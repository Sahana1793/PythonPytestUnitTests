from datetime import datetime
import pytest

from myapp.sample2 import Student

# pytest identifies fixtures in the conftest.py (any other name will not work)
#custom pytest fixture
#@pytest.fixture(scope="function") #default scope is function
@pytest.fixture
def dummy_student():
    return Student("sahana", datetime(1993,2,17),"coe",0)

# Custom fixture factory
@pytest.fixture
def make_dummy_student():
    def make_dummy_student(name,credits):
        return Student(name,datetime(1993,2,17),"coe", credits)
    return make_dummy_student

