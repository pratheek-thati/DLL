import tkinter as tk
from tkinter import messagebox

# --- 1. DOUBLY LINKED LIST CORE LOGIC ---

class Node:
    """Represents a single node in the Doubly Linked List."""
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    """Manages the overall Doubly Linked List structure and operations."""
    def __init__(self):
        self.head = None
        self.tail = None 

    def is_empty(self):
        return self.head is None

    # O(1) Insertion at Head
    def insert_at_head(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        return f"O(1) Insertion: {data} inserted at Head."

    # O(1) Insertion at End
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        return f"O(1) Insertion: {data} inserted at End."

    # O(n) Insertion in the middle
    def insert_after_value(self, target_value, data):
        if self.is_empty():
            return "Error: Cannot insert. List is empty."

        current = self.head
        # O(n) Search for the target node
        while current and current.data != target_value:
            current = current.next

        if current is None:
            return f"Error: Target value {target_value} not found."
        
        # If target is the tail, use insert_at_end logic
        if current == self.tail:
            return self.insert_at_end(data)

        # Insertion in the Middle (4 pointer changes)
        new_node = Node(data)
        N_next = current.next
        
        # 1. New node links
        new_node.prev = current
        new_node.next = N_next
        
        # 2. Neighbors link to the new node
        current.next = new_node
        N_next.prev = new_node
        
        return f"O(n) Insertion: {data} inserted after {target_value}."

    # --- DELETION ---

    # O(n) Deletion by value
    def delete_by_value(self, value):
        if self.is_empty():
            return "Error: List is empty. Cannot delete."

        current = self.head
        # O(n) Search for the node
        while current and current.data != value:
            current = current.next

        if current is None:
            return f"Error: Value {value} not found."

        return self._perform_deletion(current)

    # O(1) Deletion at Head
    def delete_head(self):
        if self.is_empty():
            return "Error: List is empty. Cannot delete Head."
        return self._perform_deletion(self.head)

    # O(1) Deletion at Tail
    def delete_tail(self):
        if self.is_empty():
            return "Error: List is empty. Cannot delete Tail."
        return self._perform_deletion(self.tail)
        
    def _perform_deletion(self, node_to_delete):
        """Internal helper for O(1) deletion logic (after search)."""
        value = node_to_delete.data
        
        # Case 1: Deleting the Head
        if node_to_delete == self.head:
            self.head = node_to_delete.next
            if self.head:
                self.head.prev = None
            else: # List became empty
                self.tail = None
        
        # Case 2: Deleting the Tail
        elif node_to_delete == self.tail:
            self.tail = node_to_delete.prev
            if self.tail:
                self.tail.next = None
        
        # Case 3: Deleting a Middle Node
        else:
            node_to_delete.prev.next = node_to_delete.next # Link previous node forward
            node_to_delete.next.prev = node_to_delete.prev # Link next node backward
        
        return f"O(1) Deletion: Node {value} deleted."

# --- 2. GUI SETUP AND VISUALIZATION LOGIC ---

class DLLSimulatorGUI:
    def __init__(self, master):
        self.master = master
        master.title("DLL Simulator - Tkinter")
        
        self.dll = DoublyLinkedList()
        self.node_width = 70
        self.node_height = 40
        self.spacing = 150 
        self.base_x = 50
        self.base_y = 100

        # --- Controls Frame ---
        control_frame = tk.Frame(master)
        control_frame.pack(pady=10)

        # Input Fields
        tk.Label(control_frame, text="Value:").pack(side=tk.LEFT, padx=5)
        self.value_entry = tk.Entry(control_frame, width=8)
        self.value_entry.pack(side=tk.LEFT, padx=5)
        
        tk.Label(control_frame, text="Target:").pack(side=tk.LEFT, padx=5)
        self.target_entry = tk.Entry(control_frame, width=8) 
        self.target_entry.pack(side=tk.LEFT, padx=5)

        # Insertion Buttons
        tk.Button(control_frame, text="Insert Head", command=lambda: self.handle_operation('insert_head'), bg='#5cb85c', fg='white').pack(side=tk.LEFT, padx=2)
        tk.Button(control_frame, text="Insert End", command=lambda: self.handle_operation('insert_end'), bg='#4cae4c', fg='white').pack(side=tk.LEFT, padx=2)
        tk.Button(control_frame, text="Insert After Target", command=lambda: self.handle_operation('insert_after'), bg='#337ab7', fg='white').pack(side=tk.LEFT, padx=2)

        # Deletion Buttons
        tk.Button(control_frame, text="Delete Head", command=lambda: self.handle_operation('delete_head'), bg='#d9534f', fg='white').pack(side=tk.LEFT, padx=2)
        tk.Button(control_frame, text="Delete Tail", command=lambda: self.handle_operation('delete_tail'), bg='#c9302c', fg='white').pack(side=tk.LEFT, padx=2)
        tk.Button(control_frame, text="Delete Value", command=lambda: self.handle_operation('delete_value'), bg='#ac2925', fg='white').pack(side=tk.LEFT, padx=2)
        
        # Traversal Buttons
        tk.Button(control_frame, text="Fwd Traversal", command=lambda: self.handle_operation('fwd_traversal'), bg='#f0ad4e', fg='white').pack(side=tk.LEFT, padx=2)
        tk.Button(control_frame, text="Bwd Traversal", command=lambda: self.handle_operation('bwd_traversal'), bg='#eea236', fg='white').pack(side=tk.LEFT, padx=2)
        
        # --- Canvas for Visualization ---
        self.canvas = tk.Canvas(master, width=900, height=300, bg='white', borderwidth=2, relief="sunken")
        self.canvas.pack(padx=10, pady=5)
        
        # --- Status Bar ---
        self.status_text = tk.StringVar()
        self.status_text.set("Status: Ready")
        self.status_label = tk.Label(master, textvariable=self.status_text, bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)

        self.draw_list() 

    def get_forward_traversal(self):
        result = "HEAD -> "
        current = self.dll.head
        while current:
            result += str(current.data)
            if current.next:
                result += " <-> "
            current = current.next
        return result + " -> NULL"

    def get_backward_traversal(self):
        result = "NULL <- "
        current = self.dll.tail
        while current:
            result += str(current.data)
            if current.prev:
                result += " <-> "
            current = current.prev
        return result + " <- TAIL"

    def handle_operation(self, op_type):
        try:
            value = self.value_entry.get()
            target_value_str = self.target_entry.get()
            data = None
            target_data = None
            message = ""

            # 1. Input Parsing and Validation
            requires_value = op_type in ['insert_head', 'insert_end', 'delete_value']
            requires_both = op_type == 'insert_after'

            if requires_value and not value:
                return messagebox.showerror("Input Error", "Enter value to operate.")
            if requires_both and (not value or not target_value_str):
                return messagebox.showerror("Input Error", "Enter both Value and Target.")
            
            # Type Conversion (Allowing both integers and strings)
            if value:
                try: data = int(value)
                except ValueError: data = value
            if target_value_str:
                try: target_data = int(target_value_str)
                except ValueError: target_data = target_value_str

            # 2. Perform Operation
            if op_type == 'insert_head':
                message = self.dll.insert_at_head(data)
            elif op_type == 'insert_end':
                message = self.dll.insert_at_end(data)
            elif op_type == 'insert_after':
                message = self.dll.insert_after_value(target_data, data)
            elif op_type == 'delete_head':
                message = self.dll.delete_head()
            elif op_type == 'delete_tail':
                message = self.dll.delete_tail()
            elif op_type == 'delete_value':
                message = self.dll.delete_by_value(data)
            elif op_type == 'fwd_traversal':
                message = self.get_forward_traversal()
            elif op_type == 'bwd_traversal':
                message = self.get_backward_traversal()
            
            # 3. Update GUI
            self.status_text.set(f"Status: {message}")
            if op_type not in ['fwd_traversal', 'bwd_traversal']:
                self.draw_list()
            self.value_entry.delete(0, tk.END)
            self.target_entry.delete(0, tk.END)

        except Exception as e:
            messagebox.showerror("Runtime Error", f"An unexpected error occurred: {e}")
            self.status_text.set("Status: ERROR - See Console/Message Box")

    def draw_list(self):
        self.canvas.delete("all")
        current = self.dll.head
        x = self.base_x
        y = self.base_y
        
        # --- Initial NULL is excluded as requested ---
        
        while current:
            # Coordinates for the current node box
            x0, y0 = x + 30, y
            x1, y1 = x0 + self.node_width, y + self.node_height
            center_x, center_y = x0 + self.node_width / 2, y + self.node_height / 2
            
            # --- Draw Node Box (Highlight Head/Tail) ---
            fill_color = "#ADD8E6" 
            outline_color = "#337AB7"
            if current == self.dll.head:
                 fill_color = "#FFA07A" # Salmon (Head)
            if current == self.dll.tail and current != self.dll.head:
                 fill_color = "#90EE90" # Pale Green (Tail)
                 
            self.canvas.create_rectangle(x0, y0, x1, y1, fill=fill_color, outline=outline_color, width=2, tags="node")
            
            # --- Draw Data ---
            self.canvas.create_text(center_x, center_y, text=str(current.data), font=('Arial', 12, 'bold'), tags="data")

            # --- Draw NEXT Pointer (Green, Upper Arrow: Current -> Next) ---
            if current.next:
                # Line goes from current node's right edge to next node's left edge
                next_start_x = x1
                next_end_x = x1 + self.spacing - self.node_width
                
                self.canvas.create_line(
                    next_start_x, center_y - 15,  
                    next_end_x, center_y - 15,  
                    arrow=tk.LAST, fill="green", width=2, tags="arrow_next"
                )
                self.canvas.create_text(
                    (next_start_x + next_end_x) / 2, center_y - 25, 
                    text="next", fill="green", font=('Arial', 8)
                )

            # --- Draw PREV Pointer (Orange, Lower Arrow: Current <- Previous) ---
            if current.prev:
                # Line goes from current node's left edge (x0) BACK to previous node's right edge (x0 - gap)
                prev_start_x = x0
                prev_end_x = x0 - (self.spacing - self.node_width)
                
                self.canvas.create_line(
                    prev_start_x, center_y + 15,  
                    prev_end_x, center_y + 15,  
                    arrow=tk.LAST, fill="orange", width=2, tags="arrow_prev"
                )
                self.canvas.create_text(
                    (prev_start_x + prev_end_x) / 2, center_y + 25, 
                    text="prev", fill="orange", font=('Arial', 8)
                )
            
            # Draw the internal 'next' and 'prev' text visually (like in the target image)
            if current.next:
                 self.canvas.create_text(center_x + self.node_width/2 + 5, center_y - 5, text="next", fill="#333", font=('Arial', 6, 'italic'))
                 self.canvas.create_text(center_x + self.node_width/2 + 5, center_y + 5, text="prev", fill="#333", font=('Arial', 6, 'italic'))


            # Move X position for the next node
            x += self.spacing
            current = current.next

        # --- Draw the final NULL box/text on the right ---
        self.canvas.create_rectangle(x + 10, y + 5, x + 40, y + self.node_height - 5, fill="#F0F0F0", outline="gray", width=1, dash=(3, 3))
        self.canvas.create_text(x + 25, y + self.node_height/2, text="NULL", fill="gray", font=('Arial', 8))

# --- 3. MAIN APPLICATION LOOP ---
if __name__ == "__main__":
    root = tk.Tk()
    app = DLLSimulatorGUI(root)
    root.mainloop()