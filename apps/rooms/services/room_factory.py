from apps.rooms.models import Room, RoomType

class RoomFactory:
    
    @staticmethod
    def create_room(number, room_type) -> Room:
        # room = Room(number=number, room_type=room_type)
        # room.save()
        # return room
        try:
            room_type = RoomType.objects.get(name=room_type_name)
        except RoomType.DoesNotExist:
            raise ValueError(f"Room type '{room_type_name}' does not exist.")

        return Room.objects.create(
            number=number,
            room_type=room_type
        )

    @staticmethod
    def create_room_type(name: str, capacity: int, description: str, base_price: float) -> RoomType:
        try:
            # Verificar si ya existe un RoomType con el mismo nombre
            existing_room_type = RoomType.objects.get(name=name)
            raise ValueError(f"Room type '{name}' already exists.")
        except RoomType.DoesNotExist:
            pass
        # Si no existe, crear el nuevo RoomType
        return RoomType.objects.create(
            name=name,
            capacity=capacity,
            description=description,
            base_price=base_price
        )
