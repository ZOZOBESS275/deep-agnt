import json
def validate_response(raw, schema):
    """Parse and validate a model's JSON reply against a {field: type} schema.

    Return the cleaned dict, or None if it cannot be trusted.
    """
    try:

        json_reply = {}
        raw_json = json.loads(raw)

        for field_name in schema:
            
            
            if field_name in raw:
                if type(raw_json[field_name])!=schema[field_name]:
                    return None
                
                else:
                    json_reply[field_name]=raw_json[field_name]
            
            else:
                return None

        return json_reply

    except Exception :

        return None
