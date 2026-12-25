from pydantic import BaseModel, Field, ConfigDict

class Scenario(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)
    hours: float = Field(ge=0, le=1e9)
    rate: float = Field(ge=0, le=1e6)
    potential: float = Field(ge=0, le=100)
    adoption: float = Field(ge=0, le=100)
    cost: float = Field(ge=0, le=1e12)
    opex: float = Field(ge=0, le=1e12)

def calculate(s: Scenario):
    hours = s.hours * s.potential / 100 * s.adoption / 100
    gross = hours * s.rate
    net = gross - s.opex
    return dict(hours=hours, gross=gross, net=net,
                roi=(net-s.cost)/s.cost*100 if s.cost else None,
                payback=s.cost/net*12 if net>0 else None)

def sensitivity(s: Scenario):
    return [dict(adoption=a, **calculate(s.model_copy(update={"adoption":a})))
            for a in sorted({max(0,s.adoption-20),s.adoption,min(100,s.adoption+20)})]
