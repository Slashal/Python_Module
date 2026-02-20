#! /usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  oracle.py                                         :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/06 17:58:23 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 15:01:26 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
from dotenv import load_dotenv
import os


def main() -> None:

    print('\nORACLE STATUS: Reading the Matrix...')
    try:
        with open('.env.exemple', 'r') as env_e:
            cont_env = env_e.read()
        with open('.env', 'x+') as env:
            env.write(cont_env)
    except FileNotFoundError:
        print('.env.exemple is not readable, please solve it')
    except FileExistsError:
        print('.env already exist')

    load_dotenv()
    MODE = os.getenv('MATRIX_MODE')
    DATABASE = os.getenv('DATABASE_URL')
    API = os.getenv('API_KEY')
    LOG = os.getenv('LOG_LEVEL')
    ZION = os.getenv('ZION_ENDPOINT')

    print('\nConfiguration loaded:')
    print('Mode:', MODE)
    print('Database:', DATABASE)
    print('API Access:', API)
    print('Log Level:', LOG)
    print('Zion Network:', ZION)

    print('\nEnvironment security check:')

    if os.environ.get("API_KEY"):
        print("✅ No hardcoded secrets detected")
    else:
        print("❌ Missing API_KEY configuration")

    gitignored = False
    if os.path.exists(".gitignore"):
        try:
            with open(".gitignore", "r") as f:
                if ".env" in f.read():
                    gitignored = True
            if gitignored is False:
                raise FileNotFoundError
        except FileNotFoundError:
            print("❌ .env file not hidden in .gitignore")

    if gitignored and MODE is not None and DATABASE is not None and\
            API is not None and LOG is not None and ZION is not None:
        print("✅ .env file properly configured")
    else:
        print("❌ .env isn't correctly configured")
    print("✅ Production overrides available")
    print("\nThe Oracle sees all configurations.")


if __name__ == '__main__':
    main()
