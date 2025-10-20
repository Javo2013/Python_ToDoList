
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        """Add data to the end of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def size(self):
        """Return number of nodes."""
        count = 0
        cur = self.head
        while cur:
            count += 1
            cur = cur.next
        return count

    def get_at_position(self, position):
        """
        Return the data at 1-indexed position. Returns None if invalid position.
        """
        if position < 1:
            return None
        index = 1
        cur = self.head
        while cur:
            if index == position:
                return cur.data
            cur = cur.next
            index += 1
        return None

    def delete_at_position(self, position):
        """
        Delete node at 1-indexed position.
        Return True if deleted, False if invalid position.
        """
        if position < 1 or not self.head:
            return False
        if position == 1:
            self.head = self.head.next
            return True
        index = 1
        prev = None
        cur = self.head
        while cur and index < position:
            prev = cur
            cur = cur.next
            index += 1
        if cur is None:
            return False
        prev.next = cur.next
        return True

    def traverse(self):
        """Yield node.data for each node (in order)."""
        cur = self.head
        while cur:
            yield cur.data
            cur = cur.next

# Task class
class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "incomplete"  # "complete" or "incomplete"

    def __str__(self):
        status = "Complete" if self.complete == "complete" else "Incomplete"
        return f"{self.name} - {status}"

# ToDoList class
class ToDoList:
    def __init__(self, list_name="My Tasks"):
        self.list_name = list_name
        self.tasks = LinkedList()

    def add_task(self, task_name):
        """Add a new task to the end of the to-do list."""
        new_task = Task(task_name)
        self.tasks.append(new_task)
        print(f"Task added: '{task_name}'")

    def complete_task(self, position):
        """
        Mark a task as complete by 1-indexed position.
        Returns True if succeeded, False otherwise.
        """
        task = self.tasks.get_at_position(position)
        if task is None:
            return False
        task.complete = "complete"
        return True

    def remove_task(self, position):
        """
        Remove a task by 1-indexed position.
        Returns True if removed, False otherwise.
        """
        return self.tasks.delete_at_position(position)

    def view_all_tasks(self):
        """Display all tasks with numbering (1-indexed)."""
        print(self.list_name)
        print("=" * len(self.list_name))
        if self.tasks.head is None:
            print("No tasks.")
            return
        index = 1
        for task in self.tasks.traverse():
            print(f"{index}. {task}")
            index += 1

    # Bonus: view only incomplete tasks
    def view_incomplete_tasks(self):
        """Display incomplete tasks and number them 1..k (only incomplete shown)."""
        print(self.list_name + " (Incomplete Tasks)")
        print("=" * (len(self.list_name) + 18))
        index = 1
        found = False
        for task in self.tasks.traverse():
            if task.complete != "complete":
                print(f"{index}. {task}")
                index += 1
                found = True
        if not found:
            print("No incomplete tasks.")

    # Bonus: get task count
    def get_task_count(self):
        return self.tasks.size()

    # Bonus: get completion stats (percent complete)
    def get_completion_stats(self):
        total = 0
        complete_count = 0
        for task in self.tasks.traverse():
            total += 1
            if task.complete == "complete":
                complete_count += 1
        if total == 0:
            return 0.0
        return (complete_count / total) * 100.0

# Test function (from the assignment)
def test_todo_list():
    """Test function to verify ToDoList functionality"""
    print("=== Testing To-Do List Implementation ===\n")
    
    # Create a new to-do list
    todo = ToDoList("School Tasks")
    
    # Test adding tasks
    print("1. Adding tasks...")
    todo.add_task("Study for math exam")
    todo.add_task("Write history essay")
    todo.add_task("Submit science project")
    todo.add_task("Read chapter 5")
    
    # Test viewing all tasks
    print("\n2. Viewing all tasks:")
    todo.view_all_tasks()
    
    # Test completing tasks
    print("\n3. Completing some tasks...")
    todo.complete_task(2)  # Complete second task
    todo.complete_task(4)  # Complete fourth task
    
    # Test viewing after completion
    print("\n4. Viewing tasks after completion:")
    todo.view_all_tasks()
    
    # Bonus: view incomplete tasks
    print("\n4b. Viewing incomplete tasks:")
    todo.view_incomplete_tasks()
    
    # Test removing tasks
    print("\n5. Removing a task...")
    todo.remove_task(3)  # Remove third task
    todo.view_all_tasks()
    
    # Test edge cases
    print("\n6. Testing edge cases...")
    print("Trying to complete task at invalid position:")
    result = todo.complete_task(10)  # Position that doesn't exist
    print(f"Result: {result}")
    
    print("Trying to remove task at invalid position:")
    result = todo.remove_task(0)  # Invalid position (should be 1-indexed)
    print(f"Result: {result}")
    
    # Bonus: stats
    print("\n7. Stats:")
    print("Task count:", todo.get_task_count())
    print("Percent complete:", todo.get_completion_stats())
    
    print("\n=== Test completed! ===")


if __name__ == "__main__":
    test_todo_list()