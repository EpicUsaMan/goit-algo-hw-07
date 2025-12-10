"""Hierarchical comment system implementation."""


class Comment:
    """Represents a comment with hierarchical reply structure."""

    def __init__(self, text, author):
        """Initialize a comment.

        Args:
            text (str): The text content of the comment
            author (str): The author of the comment
        """
        self.text = text
        self.author = author
        self.replies = []
        self.is_deleted = False

    def add_reply(self, reply):
        """Add a reply to this comment.

        Args:
            reply (Comment): The reply comment to add
        """
        self.replies.append(reply)

    def remove_reply(self):
        """Remove (soft delete) this comment.

        Sets the comment text to a standard deletion message
        and marks it as deleted.
        """
        self.text = "Цей коментар було видалено."
        self.is_deleted = True

    def display(self, indent=0):
        """Display the comment and all its replies recursively.

        Args:
            indent (int): The indentation level for hierarchical display
        """
        indent_str = "    " * indent
        print(f"{indent_str}{self.author}: {self.text}")
        for reply in self.replies:
            reply.display(indent + 1)
