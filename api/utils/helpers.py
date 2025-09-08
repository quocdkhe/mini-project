import bcrypt
from utils.exception import InvalidCredentialsException, TimeOverlappedException
from schemas.slots import TimeSlot


def hash_password(plain_password: str) -> str:
    """
        This function will hash the password using bcrypt algorithms
    """
    hashed = bcrypt.hashpw(plain_password.encode('utf-8'), bcrypt.gensalt())
    return hashed.decode('utf-8')  # Optional: store as a string


def check_password(plain_password: str, hashed_password: str) -> bool:
    """
        This function will check for password matching between password input by user and from database
    """
    if bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8')):
        return True
    else: 
        raise InvalidCredentialsException()


def check_time_overlap(slots: list[TimeSlot]):
    """
        This function will check for time overlapping
        Args: Array of TimeSlot(time_start, time_end, price)
        Returns: None if time overlap is not detected, raise an exception if found
        How to: Sort an array of time slot by time_start ascending, after that, comparing previous time_end and the next time_start
    """
    slots.sort(key=lambda slot: slot.time_start)
    for i, _ in enumerate(slots[:-1]): # Exclude the last element
        if slots[i].time_end > slots[i+1].time_start:
            pair1 = slots[i]
            pair2 = slots[i+1]
            pair1_time_start = pair1.time_start.strftime('%-H:%M')
            pair1_time_end = pair1.time_end.strftime('%-H:%M')
            pair2_time_start = pair2.time_start.strftime('%-H:%M')
            pair2_time_end = pair2.time_end.strftime('%-H:%M')
            message = f"{pair1_time_start}-{pair1_time_end} ; {pair2_time_start}-{pair2_time_end}"
            raise TimeOverlappedException(message)
    return None

