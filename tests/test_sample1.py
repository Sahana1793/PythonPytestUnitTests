from unittest import mock
import pytest
from myapp.sample3 import guess_number

#mocking the api data
@mock.patch("myapp.sample3.roll_dice")
def test_guess_number(mock_roll_dice):
    mock_roll_dice.return_value = 3
    assert  guess_number(3)=="You won!"
    mock_roll_dice.assert_called_once()

#mocking parameterization
@pytest.mark.parametrize("_input,expected",[(3,"You won!"),(4,"You lost!")])
@mock.patch("myapp.sample3.roll_dice")
def test_guess_number_1(mock_roll_dice, _input, expected):
    mock_roll_dice.return_value = 3
    assert guess_number(_input)== expected
    mock_roll_dice.assert_called_once()