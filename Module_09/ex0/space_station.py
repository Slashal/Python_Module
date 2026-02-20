#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  space_station.py                                  :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/06 18:13:25 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:05:04 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from datetime import datetime
from typing import Optional
import json
import sys
path_folder: str = input('Enter the path to generated_data folder: ')

sys.path.insert(0, path_folder)
try:
    from pydantic import BaseModel, Field, ValidationError
except ImportError:
    print("Please create a virtual environment and 'pip install pydantic'")
    exit()
try:
    from space_stations import SPACE_STATIONS
except ImportError:
    print("Please download .tar and extract it")
    exit()


class SpaceStation(BaseModel):
    """Pydantic model for space station records."""
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(None, max_length=200)


def print_station(station: SpaceStation) -> None:
    """Print a validated space station record.

    Args:
        station: Validated space station instance.
    """
    print("\n========================================")
    print("Valid station created")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size}")
    print(f"Power: {station.power_level}")
    print(f"Oxygen: {station.oxygen_level}")
    if station.is_operational is True:
        print("Status: Operational")
    else:
        print("Status: Not operational")


def main() -> None:

    print("Space Station Data Validation")
    for station in SPACE_STATIONS:
        try:
            result = SpaceStation(**station)
            print_station(result)
        except ValidationError as e:
            print("\n========================================")
            print(f"ERROR: {e.errors()[0]['loc']}: {e.errors()[0]['msg']}")
            print("Station:", station['name'])
            print(f"Your input: {e.errors()[0]['input']}")
        except Exception as e:
            print("ERROR:", e)

    try:
        path = path_folder + '/invalid_stations.json'
        with open(path, 'r') as file:
            data = json.load(file)
        for station in data:
            try:
                result = SpaceStation(**station)
                print_station(result)
            except ValidationError as e:
                print("\n========================================")
                print(f"ERROR: {e.errors()[0]['loc']}: {e.errors()[0]['msg']}")
                print("Station:", station['name'])
                print(f"Your input: {e.errors()[0]['input']}")
    except Exception as e:
        print('ERROR:', e)


if __name__ == "__main__":
    main()
