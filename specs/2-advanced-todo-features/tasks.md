---

description: "Task list template for feature implementation"
---

# Tasks: Advanced Todo Features

**Input**: Design documents from `/specs/2-advanced-todo-features/`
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

- [X] T001 Create project structure per implementation plan
- [X] T002 Initialize Python 3.13 project with pytest dependencies
- [X] T003 [P] Configure linting and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Extend Task model with priority and tags in src/models/task.py
- [X] T005 [P] Update TodoService with search, filter, sort functionality in src/services/todo_service.py
- [X] T006 [P] Update CLI interface with new commands in src/cli/main.py
- [X] T007 Update error handling and validation utilities in src/lib/utils.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Priorities and Tags to Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to assign priorities (high/medium/low) and tags/categories to tasks during creation and update

**Independent Test**: Can be fully tested by running the application, entering the 'add' command with priority and tags, and verifying that the task is created with the specified priority and tags visible when listed.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [ ] T008 [P] [US1] Unit test for Task model priority and tags functionality in tests/unit/test_task.py
- [ ] T009 [P] [US1] Unit test for TodoService add_task with priority and tags in tests/unit/test_todo_service.py

### Implementation for User Story 1

- [X] T010 [P] [US1] Extend Task model with priority and tags fields in src/models/task.py
- [X] T011 [P] [US1] Add validation for priority field in src/models/task.py
- [X] T012 [US1] Update TodoService.add_task to accept priority and tags parameters in src/services/todo_service.py
- [X] T013 [US1] Update TodoService.update_task to modify priority and tags in src/services/todo_service.py
- [X] T014 [US1] Update CLI add command to accept priority and tags input in src/cli/main.py
- [X] T015 [US1] Update CLI list command to display priority and tags in src/cli/main.py
- [X] T016 [US1] Add validation and error handling for priority and tags in src/lib/utils.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Search and Filter Tasks (Priority: P2)

**Goal**: Enable users to search and filter tasks by keyword, status, priority, and tag

**Independent Test**: Can be fully tested by adding multiple tasks with different priorities, tags, and statuses, then using search and filter commands to verify that only matching tasks are displayed.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T017 [P] [US2] Unit test for TodoService search functionality in tests/unit/test_todo_service.py
- [ ] T018 [P] [US2] Unit test for TodoService filter functionality in tests/unit/test_todo_service.py

### Implementation for User Story 2

- [X] T019 [P] [US2] Implement TodoService.search_tasks method in src/services/todo_service.py
- [X] T020 [P] [US2] Implement TodoService.filter_tasks method in src/services/todo_service.py
- [X] T021 [US2] Add CLI search command handler in src/cli/main.py
- [X] T022 [US2] Add CLI filter command handler in src/cli/main.py
- [X] T023 [US2] Update CLI main loop to recognize search and filter commands in src/cli/main.py
- [X] T024 [US2] Add validation and error handling for search and filter in src/lib/utils.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Sort Tasks (Priority: P3)

**Goal**: Enable users to sort tasks by priority, alphabetically, or by other criteria

**Independent Test**: Can be fully tested by adding multiple tasks with different priorities and titles, then using sort commands to verify that tasks are displayed in the correct order.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T025 [P] [US3] Unit test for TodoService sort functionality in tests/unit/test_todo_service.py

### Implementation for User Story 3

- [X] T026 [P] [US3] Implement TodoService.sort_tasks method in src/services/todo_service.py
- [X] T027 [US3] Add CLI sort command handler in src/cli/main.py
- [X] T028 [US3] Update CLI main loop to recognize sort command in src/cli/main.py
- [X] T029 [US3] Add validation and error handling for sort functionality in src/lib/utils.py
- [X] T030 [US3] Implement combined search/filter/sort functionality in src/services/todo_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T031 [P] Documentation updates in docs/
- [ ] T032 Code cleanup and refactoring
- [ ] T033 Performance optimization for search/filter/sort operations
- [ ] T034 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T035 Security hardening
- [ ] T036 Run quickstart.md validation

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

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
Task: "Unit test for Task model priority and tags functionality in tests/unit/test_task.py"
Task: "Unit test for TodoService add_task with priority and tags in tests/unit/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "Extend Task model with priority and tags fields in src/models/task.py"
Task: "Add validation for priority field in src/models/task.py"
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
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