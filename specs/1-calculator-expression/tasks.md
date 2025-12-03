# Tasks: Expression Calculator

**Input**: Design documents from `/specs/1-calculator-expression/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification implies the need for testing to ensure accuracy and reliability. Therefore, tests will be included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directories: `src/`, `src/calculator/`, `tests/`, `tests/unit/`, `tests/integration/`
- [ ] T002 Initialize Python project with `requirements.txt` for `pytest` in the root directory
- [ ] T003 [P] Configure `pytest` for unit and integration testing

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create `src/calculator/__init__.py`
- [ ] T005 Create `src/calculator/parser.py` (placeholder for expression parsing logic)
- [ ] T006 Create `src/calculator/evaluator.py` (placeholder for expression evaluation logic)
- [ ] T007 Create `src/main.py` (placeholder for CLI entry point)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Calculate Simple Arithmetic Expression (Priority: P1) 🎯 MVP

**Goal**: A user can input a basic arithmetic expression as a string and receive the numerical result.

**Independent Test**: Provide a valid arithmetic expression and verify the correctness of the returned numerical result.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Unit test for expression parsing in `tests/unit/test_parser.py`
- [ ] T009 [P] [US1] Unit test for expression evaluation in `tests/unit/test_evaluator.py`
- [ ] T010 [P] [US1] Integration test for CLI input/output in `tests/integration/test_cli.py`

### Implementation for User Story 1

- [ ] T011 [US1] Implement expression parsing logic in `src/calculator/parser.py`
- [ ] T012 [US1] Implement expression evaluation logic in `src/calculator/evaluator.py`
- [ ] T013 [US1] Implement CLI logic in `src/main.py` to receive input, call parser/evaluator, and print result
- [ ] T014 [US1] Add validation and error handling for invalid input and division by zero in `src/calculator/parser.py` and `src/calculator/evaluator.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Parser before evaluator
- Core implementation before CLI integration

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All tests for User Story 1 marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for expression parsing in tests/unit/test_parser.py"
Task: "Unit test for expression evaluation in tests/unit/test_evaluator.py"
Task: "Integration test for CLI input/output in tests/integration/test_cli.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence