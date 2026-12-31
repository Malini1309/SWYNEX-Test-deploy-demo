# QA Report

## Test Summary
- Total Tests: 5
- Passed: 5
- Failed: 0

## Tests Performed
1. Valid transition open to pending
2. Invalid transition closed to open
3. Unauthorized access by viewer
4. Missing input validation
5. Invalid status value validation

## Result
All invalid transitions and unauthorized access attempts were blocked successfully. The demo is ready for deployment.

## Decisions
- Only recruiter role can update application status
- Closed applications cannot be reopened
- Missing values are not replaced silently

## Limitations
- Practice data is synthetic
- Role check is simulated, not real login authentication
