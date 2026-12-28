def set_obj_attr(obj, key, val):
    setattr(obj, key, val)


def enumerate_records(records):
    for key, val in records.items():
        yield key, val
