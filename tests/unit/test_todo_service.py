"""
Unit tests for the TodoService.
"""
import unittest
from src.services.todo_service import TodoService


class TestTodoService(unittest.TestCase):
    """
    Unit tests for the TodoService class.
    """
    
    def setUp(self):
        """
        Set up a fresh TodoService instance for each test.
        """
        self.service = TodoService()
    
    def test_add_task(self):
        """
        Test that a task can be added to the service.
        """
        task = self.service.add_task("Test Task", "Test Description")
        
        self.assertEqual(len(self.service.tasks), 1)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.status, "incomplete")
    
    def test_add_task_default_description(self):
        """
        Test that a task can be added with an empty description.
        """
        task = self.service.add_task("Test Task")
        
        self.assertEqual(len(self.service.tasks), 1)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "")
        self.assertEqual(task.status, "incomplete")
    
    def test_get_all_tasks(self):
        """
        Test that all tasks can be retrieved.
        """
        self.service.add_task("Task 1", "Description 1")
        self.service.add_task("Task 2", "Description 2")
        
        tasks = self.service.get_all_tasks()
        
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")
    
    def test_get_task_by_id(self):
        """
        Test that a task can be retrieved by its ID.
        """
        task1 = self.service.add_task("Task 1", "Description 1")
        task2 = self.service.add_task("Task 2", "Description 2")
        
        retrieved_task = self.service.get_task_by_id(task1.id)
        
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.id, task1.id)
        self.assertEqual(retrieved_task.title, "Task 1")
    
    def test_get_task_by_id_not_found(self):
        """
        Test that None is returned when a task ID doesn't exist.
        """
        task = self.service.get_task_by_id(999)
        
        self.assertIsNone(task)
    
    def test_update_task(self):
        """
        Test that a task can be updated.
        """
        task = self.service.add_task("Original Title", "Original Description")
        
        updated = self.service.update_task(task.id, "New Title", "New Description")
        
        self.assertTrue(updated)
        self.assertEqual(task.title, "New Title")
        self.assertEqual(task.description, "New Description")
    
    def test_update_task_partial(self):
        """
        Test that a task can be partially updated (only title or description).
        """
        task = self.service.add_task("Original Title", "Original Description")
        
        # Update only the title
        updated = self.service.update_task(task.id, title="New Title")
        
        self.assertTrue(updated)
        self.assertEqual(task.title, "New Title")
        self.assertEqual(task.description, "Original Description")
        
        # Update only the description
        updated = self.service.update_task(task.id, description="New Description")
        
        self.assertTrue(updated)
        self.assertEqual(task.title, "New Title")
        self.assertEqual(task.description, "New Description")
    
    def test_update_task_not_found(self):
        """
        Test that updating a non-existent task returns False.
        """
        updated = self.service.update_task(999, "New Title", "New Description")
        
        self.assertFalse(updated)
    
    def test_delete_task(self):
        """
        Test that a task can be deleted.
        """
        task = self.service.add_task("Task to Delete", "Description")
        initial_count = len(self.service.tasks)
        
        deleted = self.service.delete_task(task.id)
        
        self.assertTrue(deleted)
        self.assertEqual(len(self.service.tasks), initial_count - 1)
        
        # Verify the task is no longer retrievable
        retrieved_task = self.service.get_task_by_id(task.id)
        self.assertIsNone(retrieved_task)
    
    def test_delete_task_not_found(self):
        """
        Test that deleting a non-existent task returns False.
        """
        deleted = self.service.delete_task(999)
        
        self.assertFalse(deleted)
    
    def test_mark_task_complete(self):
        """
        Test that a task can be marked as complete.
        """
        task = self.service.add_task("Test Task", "Description")
        
        marked = self.service.mark_task(task.id, "complete")
        
        self.assertTrue(marked)
        self.assertEqual(task.status, "complete")
    
    def test_mark_task_incomplete(self):
        """
        Test that a task can be marked as incomplete.
        """
        task = self.service.add_task("Test Task", "Description")
        # First mark as complete
        self.service.mark_task(task.id, "complete")
        
        # Then mark as incomplete
        marked = self.service.mark_task(task.id, "incomplete")
        
        self.assertTrue(marked)
        self.assertEqual(task.status, "incomplete")
    
    def test_mark_task_invalid_status(self):
        """
        Test that marking with an invalid status returns False.
        """
        task = self.service.add_task("Test Task", "Description")
        
        marked = self.service.mark_task(task.id, "invalid_status")
        
        self.assertFalse(marked)
        self.assertEqual(task.status, "incomplete")  # Should remain unchanged
    
    def test_mark_task_not_found(self):
        """
        Test that marking a non-existent task returns False.
        """
        marked = self.service.mark_task(999, "complete")
        
        self.assertFalse(marked)


if __name__ == "__main__":
    unittest.main()