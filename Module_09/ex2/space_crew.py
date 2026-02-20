#! /usr/bin/env python3
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  space_crew.py                                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/07 15:13:41 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:07:05 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from datetime import datetime
from typing import List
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
    from space_missions import SPACE_MISSIONS
except ImportError:
    print("Please download .tar and extract it:")
    exit()


class IdError(Exception):
    """Raised when an identifier is invalid."""
    pass


class RankError(Exception):
    """Raised when required ranks are missing."""
    pass


class LongError(Exception):
    """Raised when long mission staffing is invalid."""
    pass


class ActiveError(Exception):
    """Raised when an inactive crew member is present."""
    pass


class Rank(Enum):
    """Enumeration of crew ranks."""
    CADET = 'cadet'
    OFFICER = 'officer'
    LIEUTENANT = 'lieutenant'
    CAPTAIN = 'captain'
    COMMANDER = 'commander'


class CrewMember(BaseModel):
    """Pydantic model for a crew member."""
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    """Pydantic model for space missions.

    Raises:
        IdError: If the mission ID format is invalid.
        RankError: If required ranks are missing.
        LongError: If long mission staffing is invalid.
        ActiveError: If any crew member is inactive.
    """
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field('planned')
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def check_id(self) -> "SpaceMission":
        """Validate the mission ID prefix.

        Raises:
            IdError: If the mission ID does not start with "M".

        Returns:
            Self instance after validation.
        """
        if self.mission_id.startswith('M') is False:
            raise IdError
        return self

    @model_validator(mode='after')
    def check_rank(self) -> "SpaceMission":
        """Validate required commander or captain presence.

        Raises:
            RankError: If no commander or captain is present.

        Returns:
            Self instance after validation.
        """
        commander_count = 0
        captain_count = 0
        for member in self.crew:
            if member.rank == Rank.CAPTAIN:
                captain_count += 1
            elif member.rank == Rank.COMMANDER:
                commander_count += 1
        if captain_count == 0:
            if commander_count == 0:
                raise RankError
        return self

    @model_validator(mode='after')
    def check_long(self) -> "SpaceMission":
        """Validate staffing requirements for long missions.

        Raises:
            LongError: If experienced crew ratio is too low.

        Returns:
            Self instance after validation.
        """
        if self.duration_days > 365:
            xp_member = 0
            for member in self.crew:
                if member.years_experience > 5:
                    xp_member += 1
            if xp_member/len(self.crew) < 0.5:
                raise LongError
        return self

    @model_validator(mode='after')
    def check_active(self) -> "SpaceMission":
        """Ensure all crew members are active.

        Raises:
            ActiveError: If any crew member is inactive.

        Returns:
            Self instance after validation.
        """
        for member in self.crew:
            if member.is_active is False:
                raise ActiveError
        return self


def print_mission(mission: SpaceMission) -> None:
    """Print a validated mission summary.

    Args:
        mission: Validated mission instance.
    """
    print("\n========================================")
    print("Valid mission created")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    [print(f"- {member.name} ({member.rank}) - {member.specialization}")
     for member in mission.crew]


def main() -> None:

    print("Alien Contact Log Validation")
    for mission in SPACE_MISSIONS:
        try:
            result = SpaceMission(**mission)
            print_mission(result)
        except ValidationError as e:
            print("\n========================================")
            print(f"ERROR: {e.errors()[0]['loc']}: {e.errors()[0]['msg']}")
        except IdError:
            print("\n========================================")
            print("Mission ID must start with 'M'")
            print("Mission_id:", mission['mission_id'])
        except RankError:
            print("\n========================================")
            print("Must have at least one Commander or Captain")
            print("Mission_id:", mission['mission_id'])
        except LongError:
            print("\n========================================")
            print("Long missions (> 365 days) need ", end='')
            print("50% experienced crew (5+ years)")
            print("Mission_id:", mission['mission_id'])
        except ActiveError:
            print("\n========================================")
            print("All crew members must be active")
            print("Mission_id:", mission['mission_id'])

    try:
        path = path_folder + '/space_missions.json'
        with open(path, 'r') as file:
            data = json.load(file)
        for mission in data:
            try:
                result = SpaceMission(**mission)
                print_mission(result)
            except ValidationError as e:
                print("\n========================================")
                print(f"ERROR: {e.errors()[0]['loc']}: {e.errors()[0]['msg']}")
            except IdError:
                print("\n========================================")
                print("Mission ID must start with 'M'")
                print("Mission_id:", mission['mission_id'])
            except RankError:
                print("\n========================================")
                print("Must have at least one Commander or Captain")
                print("Mission_id:", mission['mission_id'])
            except LongError:
                print("\n========================================")
                print("Long missions (> 365 days) need ", end='')
                print("50% experienced crew (5+ years)")
                print("Mission_id:", mission['mission_id'])
            except ActiveError:
                print("\n========================================")
                print("All crew members must be active")
                print("Mission_id:", mission['mission_id'])
    except Exception as e:
        print("\n========================================")
        print("ERROR:", e)


if __name__ == "__main__":
    main()
