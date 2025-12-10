"""Tests for comments module."""

import pytest
from io import StringIO
import sys
from src.utils.comments import Comment


class TestComment:
    """Test cases for Comment class."""

    def test_comment_creation(self):
        """Test that a comment is created with correct initial values."""
        comment = Comment("Test text", "Author")
        assert comment.text == "Test text"
        assert comment.author == "Author"
        assert comment.replies == []
        assert comment.is_deleted is False

    def test_add_single_reply(self):
        """Test adding a single reply to a comment."""
        root = Comment("Root comment", "Author1")
        reply = Comment("Reply comment", "Author2")
        root.add_reply(reply)
        assert len(root.replies) == 1
        assert root.replies[0] == reply

    def test_add_multiple_replies(self):
        """Test adding multiple replies to a comment."""
        root = Comment("Root comment", "Author1")
        reply1 = Comment("Reply 1", "Author2")
        reply2 = Comment("Reply 2", "Author3")
        reply3 = Comment("Reply 3", "Author4")
        root.add_reply(reply1)
        root.add_reply(reply2)
        root.add_reply(reply3)
        assert len(root.replies) == 3
        assert root.replies[0] == reply1
        assert root.replies[1] == reply2
        assert root.replies[2] == reply3

    def test_remove_reply(self):
        """Test removing (soft deleting) a comment."""
        comment = Comment("Original text", "Author")
        comment.remove_reply()
        assert comment.text == "Цей коментар було видалено."
        assert comment.is_deleted is True

    def test_remove_reply_preserves_children(self):
        """Test that removing a comment preserves its replies."""
        root = Comment("Root comment", "Author1")
        reply = Comment("Reply comment", "Author2")
        root.add_reply(reply)
        root.remove_reply()
        assert root.text == "Цей коментар було видалено."
        assert root.is_deleted is True
        assert len(root.replies) == 1
        assert root.replies[0] == reply

    def test_nested_replies(self):
        """Test nested reply structure."""
        root = Comment("Root", "Author1")
        reply1 = Comment("Reply 1", "Author2")
        reply1_1 = Comment("Reply 1.1", "Author3")
        root.add_reply(reply1)
        reply1.add_reply(reply1_1)
        assert len(root.replies) == 1
        assert len(root.replies[0].replies) == 1
        assert root.replies[0].replies[0].text == "Reply 1.1"

    def test_display_single_comment(self):
        """Test displaying a single comment."""
        comment = Comment("Test comment", "Author")
        captured_output = StringIO()
        sys.stdout = captured_output
        comment.display()
        sys.stdout = sys.__stdout__
        assert captured_output.getvalue() == "Author: Test comment\n"

    def test_display_with_replies(self):
        """Test displaying a comment with replies."""
        root = Comment("Root comment", "Author1")
        reply = Comment("Reply comment", "Author2")
        root.add_reply(reply)
        captured_output = StringIO()
        sys.stdout = captured_output
        root.display()
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        assert "Author1: Root comment\n" in output
        assert "    Author2: Reply comment\n" in output

    def test_display_nested_structure(self):
        """Test displaying nested comment structure."""
        root = Comment("Яка чудова книга!", "Бодя")
        reply1 = Comment("Книга повне розчарування :(", "Андрій")
        reply2 = Comment("Що в ній чудового?", "Марина")
        root.add_reply(reply1)
        root.add_reply(reply2)
        reply1_1 = Comment(
            "Не книжка, а перевели купу паперу ні нащо...", "Сергій"
        )
        reply1.add_reply(reply1_1)
        reply1.remove_reply()

        captured_output = StringIO()
        sys.stdout = captured_output
        root.display()
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        assert "Бодя: Яка чудова книга!\n" in output
        assert "    Андрій: Цей коментар було видалено.\n" in output
        assert "        Сергій: Не книжка, а перевели купу паперу ні нащо...\n" in output
        assert "    Марина: Що в ній чудового?\n" in output

    def test_display_indentation_levels(self):
        """Test correct indentation at different levels."""
        level0 = Comment("Level 0", "Author0")
        level1 = Comment("Level 1", "Author1")
        level2 = Comment("Level 2", "Author2")
        level3 = Comment("Level 3", "Author3")

        level0.add_reply(level1)
        level1.add_reply(level2)
        level2.add_reply(level3)

        captured_output = StringIO()
        sys.stdout = captured_output
        level0.display()
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        lines = output.split('\n')
        assert lines[0] == "Author0: Level 0"
        assert lines[1] == "    Author1: Level 1"
        assert lines[2] == "        Author2: Level 2"
        assert lines[3] == "            Author3: Level 3"

    def test_empty_text_comment(self):
        """Test creating a comment with empty text."""
        comment = Comment("", "Author")
        assert comment.text == ""
        assert comment.author == "Author"

    def test_multiple_remove_reply_calls(self):
        """Test calling remove_reply multiple times."""
        comment = Comment("Original text", "Author")
        comment.remove_reply()
        first_deletion_text = comment.text
        comment.remove_reply()
        assert comment.text == first_deletion_text
        assert comment.is_deleted is True
