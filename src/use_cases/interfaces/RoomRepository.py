from abc import ABC, abstractmethod
from typing import List, Optional
from src.entities.Room import Room


class RoomRepository(ABC):
    @abstractmethod
    def save_room(self, room: Room) -> Room:
        """Persist a room entity."""
        pass

    @abstractmethod
    def find_room_by_id(self, room_id: str) -> Optional[Room]:
        """Find a room by id."""
        pass

    @abstractmethod
    def find_all_rooms(self) -> List[Room]:
        """Retrieve all rooms."""
        pass
