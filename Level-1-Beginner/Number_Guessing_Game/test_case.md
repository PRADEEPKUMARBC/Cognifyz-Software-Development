# Test Cases – Number Guessing Game

## 1. Testing Overview

This document describes the test cases used to verify the functionality of the Number Guessing Game.

The main purpose of testing is to ensure that the game correctly identifies high guesses, low guesses and correct guesses.

## 2. Test Cases

| Test Case ID | Test Scenario | Input | Expected Result |
|---|---|---|---|
| TC01 | Guess a number smaller than the secret number | 3 (secret number: 7) | Your guess is too low |
| TC02 | Guess a number greater than the secret number | 9 (secret number: 7) | Your guess is too high |
| TC03 | Guess the correct number | 7 (secret number: 7) | Congratulations message |
| TC04 | Check initial attempts | Start game | Player gets 7 attempts |
| TC05 | Check attempt reduction | Enter an incorrect guess | Attempts decrease by 1 |
| TC06 | Guess correctly on the first attempt | 7 (secret number: 7) | Game ends successfully |
| TC07 | Guess correctly on the last attempt | Correct guess on attempt 7 | Game ends successfully |
| TC08 | Use all seven attempts without guessing correctly | Seven incorrect guesses | Game ends and displays the secret number |
| TC09 | Check random number generation | Restart the game | A number between 1 and 10 is generated |
| TC10 | Check game termination after winning | Enter correct number | Guessing loop stops |

## 3. Boundary Testing

| Test Case ID | Input | Expected Result |
|---|---|---|
| TC11 | 1 | Valid number |
| TC12 | 10 | Valid number |
| TC13 | 0 | Currently accepted, but outside the intended range |
| TC14 | 11 | Currently accepted, but outside the intended range |

## 4. Test Execution Summary

| Testing Area | Expected Status |
|---|---|
| Random number generation | To be tested |
| High guess condition | To be tested |
| Low guess condition | To be tested |
| Correct guess condition | To be tested |
| Attempt counter | To be tested |
| Winning condition | To be tested |
| Losing condition | To be tested |

## 5. Known Limitations

1. The program currently accepts numbers outside the intended range of 1 to 10.
2. Entering alphabetic characters causes a ValueError.
3. The program does not provide an option to restart the game without running the program again.

## 6. Conclusion

The test cases cover the main game conditions, attempt management, random number generation and game termination.

Testing helps identify errors and ensures that the program behaves according to the defined game rules.