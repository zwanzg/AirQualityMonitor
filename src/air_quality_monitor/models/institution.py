from dataclasses import dataclass


@dataclass
class Institution:
  name: str
  email: str
  is_active: bool = True
  
  def __post_init__(self):
    if not self.name.strip():
        raise ValueError("Institution name cannot be empty.")

    if not self.email.strip():
        raise ValueError("Institution email cannot be empty.")