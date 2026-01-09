---

description: "Task list for Todo In-Memory Python Console App"
---

# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/1-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan (src/, tests/, etc.)
- [X] T002 [P] Create directory structure: src/models/, src/services/, src/cli/, src/lib/
- [X] T003 [P] Create test directory structure: tests/unit/, tests/integration/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T004 Create Task model in src/models/task.py
- [X] T005 [P] Create TodoService in src/services/todo_service.py
- [X] T006 Create utility functions in src/lib/utils.py
- [ ] T007 [P] Create unit test framework using unittest in tests/unit/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with a title and description

**Independent Test**: Can be fully tested by running the application, entering the 'add' command, providing a title and description, and verifying that the task appears in the list with a unique ID and 'incomplete' status

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T008 [P] [US1] Unit test for Task model in tests/unit/test_task.py
- [X] T009 [P] [US1] Unit test for add functionality in tests/unit/test_todo_service.py

### Implementation for User Story 1

- [X] T010 [P] [US1] Implement Task model with id, title, description, status in src/models/task.py
- [X] T011 [US1] Implement add_task method in src/services/todo_service.py
- [X] T012 [US1] Implement add command in src/cli/main.py
- [X] T013 [US1] Add validation for empty titles in src/lib/utils.py
- [X] T014 [US1] Add error handling for invalid inputs in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List All Tasks (Priority: P1)

**Goal**: Enable users to view all tasks in their todo list with their ID, title, description, and status

**Independent Test**: Can be fully tested by adding a few tasks, then using the 'list' command to display all tasks with their details and status indicators

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T015 [P] [US2] Unit test for list functionality in tests/unit/test_todo_service.py
- [X] T016 [P] [US2] Integration test for CLI list command in tests/integration/test_cli.py

### Implementation for User Story 2

- [X] T017 [P] [US2] Implement get_all_tasks method in src/services/todo_service.py
- [X] T018 [US2] Implement list command in src/cli/main.py
- [X] T019 [US2] Format task display in src/cli/main.py
- [X] T020 [US2] Handle empty list case in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete by specifying the task ID

**Independent Test**: Can be fully tested by adding a task, using the 'mark' command with a valid task ID, and verifying that the task status changes accordingly

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T021 [P] [US3] Unit test for mark functionality in tests/unit/test_todo_service.py
- [X] T022 [P] [US3] Integration test for CLI mark command in tests/integration/test_cli.py

### Implementation for User Story 3

- [X] T023 [P] [US3] Implement mark_task method in src/services/todo_service.py
- [X] T024 [US3] Implement mark command in src/cli/main.py
- [X] T025 [US3] Add validation for task existence in src/services/todo_service.py
- [X] T026 [US3] Add validation for status values in src/lib/utils.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all be independently functional

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Enable users to update the title and description of existing tasks by specifying the task ID

**Independent Test**: Can be fully tested by adding a task, using the 'update' command with a valid task ID and new details, and verifying that the task information is updated

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T027 [P] [US4] Unit test for update functionality in tests/unit/test_todo_service.py
- [ ] T028 [P] [US4] Integration test for CLI update command in tests/integration/test_cli.py

### Implementation for User Story 4

- [X] T029 [P] [US4] Implement update_task method in src/services/todo_service.py
- [X] T030 [US4] Implement update command in src/cli/main.py
- [X] T031 [US4] Add validation for task existence in src/services/todo_service.py
- [X] T032 [US4] Add validation for empty titles in src/lib/utils.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all be independently functional

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Enable users to delete tasks from their todo list by specifying the task ID

**Independent Test**: Can be fully tested by adding a task, using the 'delete' command with the task ID, and verifying that the task is removed from the list

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T033 [P] [US5] Unit test for delete functionality in tests/unit/test_todo_service.py
- [ ] T034 [P] [US5] Integration test for CLI delete command in tests/integration/test_cli.py

### Implementation for User Story 5

- [X] T035 [P] [US5] Implement delete_task method in src/services/todo_service.py
- [X] T036 [US5] Implement delete command in src/cli/main.py
- [X] T037 [US5] Add validation for task existence in src/services/todo_service.py
- [ ] T038 [US5] Add confirmation prompt for delete (optional) in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T039 [P] Documentation updates in README.md
- [ ] T040 Code cleanup and refactoring
- [ ] T041 Performance optimization across all stories
- [ ] T042 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T043 Security hardening
- [ ] T044 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model in tests/unit/test_task.py"
Task: "Unit test for add functionality in tests/unit/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "Implement Task model with id, title, description, status in src/models/task.py"
Task: "Implement add_task method in src/services/todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence