from typing import NamedTuple, Optional
from core.util import build
from datetime import datetime


class Place(NamedTuple):
    id: int
    name: str
    address: str
    latitude: float
    longitude: float


class Event(NamedTuple):
    id: int
    title: str
    slug: str
    start_datetime: int
    end_datetime: int
    online_locations: str
    tags: tuple[str, ...]
    place: Place
    isRecurrent: Optional[bool] = None
    description: Optional[str] = None
    multidate: Optional[bool] = None
    parentId: Optional[int] = None

    @classmethod
    def build(cls, obj: dict):
        for k, tp in {
            'place': Place
        }.items():
            v = obj.get(k)
            if v:
                obj[k] = build(tp, v)
        obj['tags'] = tuple(obj.get('tags', []))
        rec = obj.get("recurrent", False)
        if isinstance(rec, dict) and rec:
            obj['isRecurrent'] = True
        elif rec is None:
            obj['isRecurrent'] = True
        return build(cls, obj)

    def get_start_date(self):
        return datetime.fromtimestamp(self.start_datetime)


class Tag(NamedTuple):
    tag: str
    count: int
    start_datetime: int
    end_datetime: int = None
    alias: tuple[str, ...] = tuple()

    def get_start_date(self):
        return datetime.fromtimestamp(self.start_datetime)

    def get_end_date(self):
        return datetime.fromtimestamp(self.end_datetime)
