# Feature Specification: Mark Task

**Feature Branch**: `1-todo-app`
**Created**: 2025-01-07
**Status**: Draft
**Input**: User description: "Mark task as complete/incomplete (by ID) functionality for the Todo In-Memory Python Console App"

## Objective

Enable users to mark tasks as complete or incomplete by specifying the task ID.

## Requirements

- System MUST accept 'mark' command from the command-line interface
- System MUST prompt for the task ID and desired status (complete/incomplete)
- System MUST validate that the task ID exists before attempting to change status
- System MUST update the task's status in memory to either 'complete' or 'incomplete'
- System MUST handle cases where the user provides invalid status values

## Acceptance Criteria

1. When user enters 'mark' command with valid ID and 'complete', task status changes to 'complete'
2. When user enters 'mark' command with valid ID and 'incomplete', task status changes to 'incomplete'
3. When user enters 'mark' command with invalid ID, appropriate error message is displayed
4. When user enters 'mark' command with invalid status, appropriate error message is displayed
5. System displays confirmation message after successfully changing task status

## Edge Cases

- What happens when a user enters a non-existent task ID?
- How does system handle invalid status values (not 'complete' or 'incomplete')?
- What happens when a user tries to mark an already complete task as complete?
- What happens when a user tries to mark an already incomplete task as incomplete?
- How does the system handle special characters in status values?