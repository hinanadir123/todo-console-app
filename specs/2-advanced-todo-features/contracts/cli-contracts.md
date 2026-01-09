# CLI Contracts: Advanced Todo Features

## Command Interface Specifications

### Extended Add Command
**Command**: `add`
**Purpose**: Add a new task with priority and tags
**Input**:
- Title (required)
- Description (optional)
- Priority (optional, default: 'medium')
- Tags (optional, comma-separated)

**Output**:
- Success: "Task added with ID: {id}"
- Error: Appropriate error message

**Example**:
```
> add
Title: Prepare presentation
Description: Slides for quarterly review
Priority (high/medium/low): high
Tags (comma-separated): work,presentation
Task added with ID: 5
```

### Search Command
**Command**: `search <keyword>`
**Purpose**: Find tasks containing the keyword in title or description
**Input**:
- Keyword to search for

**Output**:
- List of matching tasks with ID, title, description, status, priority, and tags
- Message if no matches found

**Example**:
```
> search presentation
ID: 5 | Title: Prepare presentation | Description: Slides for quarterly review | Status: incomplete | Priority: high | Tags: work, presentation
```

### Filter Command
**Command**: `filter <criteria> <value>`
**Purpose**: Display tasks matching the specified criteria
**Input**:
- Criteria: 'status', 'priority', or 'tag'
- Value: The specific value to filter by

**Output**:
- List of tasks matching the criteria
- Message if no matches found

**Example**:
```
> filter priority high
ID: 5 | Title: Prepare presentation | Description: Slides for quarterly review | Status: incomplete | Priority: high | Tags: work, presentation

> filter tag work
ID: 5 | Title: Prepare presentation | Description: Slides for quarterly review | Status: incomplete | Priority: high | Tags: work, presentation
```

### Sort Command
**Command**: `sort <method>`
**Purpose**: Display tasks sorted by the specified method
**Input**:
- Method: 'priority' or 'alphabetical'

**Output**:
- List of all tasks sorted according to the specified method

**Example**:
```
> sort priority
ID: 5 | Title: Prepare presentation | Description: Slides for quarterly review | Status: incomplete | Priority: high | Tags: work, presentation
ID: 2 | Title: Walk the dog | Description: | Status: complete | Priority: medium | Tags: personal
ID: 1 | Title: Buy groceries | Description: Milk, bread, eggs, fruits | Status: incomplete | Priority: low | Tags: home
```

### Combined Operations
**Commands**: Combinations of search, filter, and sort
**Purpose**: Allow users to chain operations for more complex queries
**Input**: Multiple parameters for different operations
**Output**: Results that satisfy all specified conditions and are ordered as requested

**Example**:
```
> search presentation filter priority high sort alphabetical
ID: 5 | Title: Prepare presentation | Description: Slides for quarterly review | Status: incomplete | Priority: high | Tags: work, presentation
```