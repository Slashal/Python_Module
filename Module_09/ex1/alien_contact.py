#! /usr/bin/env python3
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  alien_contact.py                                  :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/07 14:02:08 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:06:32 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from datetime import datetime
from typing import Optional
from enum import Enum
import json
import sys
path_folder: str = input('Enter the path to generated_data folder: ')
sys.path.insert(0, path_folder)
try:
    from pydantic import BaseModel, Field, ValidationError, model_validator
except ImportError:
    print("Please create a virtual environment and 'pip install pydantic'")
    exit()
try:
    from alien_contacts import ALIEN_CONTACTS
except ImportError:
    print("Please download .tar and extract it")
    exit()


class IdError(Exception):
    pass


class PhysicalError(Exception):
    pass


class TelepathicError(Exception):
    pass


class StrongError(Exception):
    pass


class ContactType(Enum):
    """Enumeration of supported contact types."""
    RADIO = 'radio'
    VISUAL = 'visual'
    PHYSICAL = 'physical'
    TELEPATHIC = 'telepathic'


class AlienContact(BaseModel):
    """Pydantic model for alien contact reports.

    Raises:
        IdError: If the contact ID format is invalid.
        PhysicalError: If a physical contact is not verified.
        TelepathicError: If telepathic contacts have too few witnesses.
        StrongError: If strong signals lack a message.
    """
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def check_id_format(self) -> "AlienContact":
        """Validate the contact ID prefix.

        Raises:
            IdError: If the contact ID does not start with "AC".

        Returns:
            Self instance after validation.
        """
        if self.contact_id.startswith('AC') is False:
            raise IdError
        return self

    @model_validator(mode='after')
    def check_physical(self) -> "AlienContact":
        """Validate physical contacts are verified.

        Raises:
            PhysicalError: If a physical contact is unverified.

        Returns:
            Self instance after validation.
        """
        if self.contact_type == ContactType.PHYSICAL:
            if self.is_verified is False:
                raise PhysicalError
        return self

    @model_validator(mode='after')
    def check_telepathic(self) -> "AlienContact":
        """Validate telepathic contacts witness count.

        Raises:
            TelepathicError: If witness count is below 3.

        Returns:
            Self instance after validation.
        """
        if self.contact_type == ContactType.TELEPATHIC:
            if self.witness_count < 3:
                raise TelepathicError
        return self

    @model_validator(mode='after')
    def check_strong(self) -> "AlienContact":
        """Validate strong signals include a message.

        Raises:
            StrongError: If a strong signal lacks a message.

        Returns:
            Self instance after validation.
        """
        if self.signal_strength > 7.0:
            if self.message_received is None:
                raise StrongError
        return self


def print_contact(contact: AlienContact) -> None:
    """Print a validated alien contact report.

    Args:
        contact: Validated alien contact instance.
    """
    print("\n========================================")
    print("Valid contact report")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    print(f"Message: {contact.message_received}")


def main() -> None:
    print("Alien Contact Log Validation")
    for contact in ALIEN_CONTACTS:
        try:
            result = AlienContact(**contact)
            print_contact(result)
        except ValidationError as e:
            print("\n========================================")
            print(f"ERROR: {e.errors()[0]['loc']}: {e.errors()[0]['msg']}")
            print("Station:", contact['contact_id'])
            print(f"Your input: {e.errors()[0]['input']}")
        except IdError:
            print("\n========================================")
            print("ERROR: Contact ID must start with 'AC' (Alien Contact)")
            print("contact_id:", contact['contact_id'])
        except PhysicalError:
            print("\n========================================")
            print("ERROR: Physical contact must be verified")
            print("contact_id:", contact['contact_id'])
        except TelepathicError:
            print("\n========================================")
            print("Telepathic contact requires at least 3 witnesses")
            print("contact_id:", contact['contact_id'])
        except StrongError:
            print("\n========================================")
            print("Strong signals (> 7.0) should include received messages")
            print("contact_id:", contact['contact_id'])
        except Exception as e:
            print("\n========================================")
            print("ERROR:", e)
            print("contact_id:", contact['contact_id'])

    try:
        path = path_folder + '/invalid_contacts.json'
        with open(path, 'r') as file:
            data = json.load(file)

        for contact in data:
            try:
                result = AlienContact(**contact)
                print_contact(result)
            except ValidationError as e:
                print("\n========================================")
                print(f"ERROR: {e.errors()[0]['loc']}: {e.errors()[0]['msg']}")
                print("Station:", contact['contact_id'])
                print(f"Your input: {e.errors()[0]['input']}")
            except IdError:
                print("\n========================================")
                print("ERROR: Contact ID must start with 'AC' (Alien Contact)")
                print("contact_id:", contact['contact_id'])
            except PhysicalError:
                print("\n========================================")
                print("ERROR: Physical contact must be verified")
                print("contact_id:", contact['contact_id'])
            except TelepathicError:
                print("\n========================================")
                print("Telepathic contact requires at least 3 witnesses")
                print("contact_id:", contact['contact_id'])
            except StrongError:
                print("\n========================================")
                print("Strong signals (>7.0) should include received messages")
                print("contact_id:", contact['contact_id'])
            except Exception as e:
                print("\n========================================")
                print("ERROR:", e)
                print("contact_id:", contact['contact_id'])
    except Exception as e:
        print("\n========================================")
        print("ERROR:", e)


if __name__ == "__main__":
    main()
