from pydantic import BaseModel, ValidationError, Field
import os
import json

class Static_param(BaseModel):
    port: str
    n: str
    reasoning: str
    model: str
    mmproj: str
    md: str


def get_static_params() -> Static_param:
    try:
        static_params: Static_param = Static_param.model_validate({
            "port" : os.environ['PORT'],
            #n-predict: nombre max de token generé
            "n" : os.environ['N_PREDICT'],
            "reasoning" : os.environ['REASONING'],
            "model" : os.environ['MODEL'],
            "mmproj": os.environ['MMPROJ'],
            # model-draft
            "md" : os.environ['MDRAFT'],
        })
    except (ValidationError) as e:
            print(f"[Static_param initialisation error] {e}")
            exit(1)
    return static_params