"""Defines classes for representing files and directories in a directory tree."""


class File:
    """Represents a file with a name and size in bytes."""

    def __init__(self, name: str, size: int):
        self.name = name
        self.size = size


class DirectoryNotFoundError(Exception):
    """Raised when a child directory cannot be found."""

    pass


class Directory:
    """Represents a directory containing files and child directories."""

    def __init__(self, name: str, parent: "Directory | None"):
        self.name = name
        self.parent = parent
        self.contents = []

    def add_directory(self, directory_name: str) -> None:
        """Adds a child directory with the given name."""
        new_directory = Directory(directory_name, self)
        self.contents.append(new_directory)

    def add_file(self, file_name: str, file_size: int) -> None:
        """Adds a file with the given name and size in bytes."""
        new_file = File(file_name, file_size)
        self.contents.append(new_file)

    def total_size(self) -> int:
        """Returns the total size of files in this directory and its descendants."""
        size = 0
        for child in self.contents:
            if isinstance(child, File):
                size += child.size
            else:
                size += child.total_size()
        return size

    def has_child_directory(self, directory_name: str) -> bool:
        """Returns whether this directory has a direct child with the given name."""
        for child in self.contents:
            if isinstance(child, Directory) and child.name == directory_name:
                return True
        return False

    def get_child_directory(self, directory_name: str) -> "Directory":
        """Returns a direct child directory by name.

        Raises:
            DirectoryNotFoundError: If no direct child has the given name.
        """
        for child in self.contents:
            if isinstance(child, Directory) and child.name == directory_name:
                return child
        raise DirectoryNotFoundError
