#!/usr/bin/env python3.10
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_analytics_dashboard.py                         :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: hguesne <hguesne@student.42lehavre.fr>    +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/20 05:04:33 by hguesne         #+#    #+#               #
#  Updated: 2026/02/20 05:13:36 by hguesne         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def set_data() -> dict:
    """Return the game analytics database

    Returns:
        dict: Contains players, sessions, game modes and achievements data
    """
    dict = {'players':
            {'alice': {'favorite_mode': 'ranked',
                       'achievements': ['first_kill', 'level_10',
                                        'boss_slayer', 'level_master',
                                        'speed_runner']},

             'bob': {'favorite_mode': 'ranked',
                     'achievements': ['first_kill', 'level_10',
                                      'boss_slayer']},

             'charlie': {'favorite_mode': 'competitive',
                         'achievements': ['explorer', 'combo_king',
                                          'pixel_perfect', 'treasure_seeker',
                                          'boss_hunter', 'easter_egg_hunter',
                                          'lore_hunter']},

             'diana': {'favorite_mode': 'casual', 'achievements': []}},

            'sessions': [{'player': 'alice', 'score':
                          2300, 'mode': 'ranked', 'region': 'central'},
                         {'player': 'bob', 'score':
                          1800, 'mode': 'competitive', 'region': 'north'},
                         {'player': 'charlie', 'score': 2150, 'mode':
                          'competitive', 'region': 'central'},
                         {'player': 'diana', 'score':
                          2050, 'mode': 'casual', 'region': 'east'}],

            'game_modes': ['casual', 'competitive', 'ranked'],

            'achievements': ['first_kill', 'level_master', 'level_10',
                             'speed_runner', 'boss_slayer', 'treasure_seeker',
                             'boss_hunter', 'pixel_perfect', 'combo_king',
                             'explorer', 'easter_egg_hunter', 'lore_hunter']}

    return dict


def check_add_list(data: list, string: str) -> None:
    """Check if string exists in list, then append if not

    Args:
        data (list): Target list to check and modify
        string (str): String to check and potentially add
    """
    error = False
    for player in data:
        if player == string:
            error = True

    if error is False:
        data.append(string)


def ft_high_scorer(high_scorer: list, data: list) -> None:
    """Filter and store players with scores above 2000

    Args:
        high_scorer (list): List to store high scoring players
        data (list): List of session data with scores
    """
    [check_add_list(high_scorer, item['player']) for item in data
     if item['score'] > 2000]


def ft_active_player(active_player: list, data: dict) -> None:
    """Filter and store players with at least one achievement

    Args:
        active_player (list): List to store active players
        data (dict): Dictionary of player data
    """
    [check_add_list(active_player, keys)
     for keys, item in data.items() if len(item['achievements']) > 0]


def ft_score_doubled(doubled_score: list, data: list) -> None:
    """Calculate and store doubled scores from all sessions

    Args:
        doubled_score (list): List to store doubled scores
        data (list): List of session data with scores
    """
    [doubled_score.append(item['score'] * 2) for item in data if
     item['score'] * 2 > item['score']]


def ft_count_mode(mode: str, session: list) -> int:
    """Count sessions with a specific game mode

    Args:
        mode (str): Game mode to count
        session (list): List of session data

    Returns:
        int: Number of sessions with the specified mode
    """
    count = 0
    for game_mode in session:
        if game_mode['mode'] == mode:
            count += 1

    return count


def ft_player_mode(player_mode: dict, game_mode: list, sessions: list) -> None:
    """Count sessions for each game mode and store in dictionary

    Args:
        player_mode (dict): Dictionary to store mode counts
        game_mode (list): List of game modes to analyze
        sessions (list): List of session data
    """
    {player_mode.update({mode: ft_count_mode(mode, sessions)})
     for mode in game_mode}


def ft_player_score(player_score: dict, data: list) -> None:
    """Map player names to their session scores

    Args:
        player_score (dict): Dictionary to store player scores
        data (list): List of session data
    """
    {player_score.update({item['player']: item['score']})
     for item in data}


def ft_achievement_count(achievement_count: dict, data: dict) -> None:
    """Count achievements for each player

    Args:
        achievement_count (dict): Dictionary to store achievement counts
        data (dict): Dictionary of player data
    """
    {achievement_count.update({player: len(values['achievements'])})
     for player, values in data.items()
     if len(values['achievements']) > 0}


def ft_unique_player(unique_player: set, data: dict) -> None:
    """Add all unique player names to a set

    Args:
        unique_player (set): Set to store unique player names
        data (dict): Dictionary of player data
    """
    set(unique_player.add(player) for player in data)


def ft_common_achievement(unique_achievement: set, data: dict) -> None:
    """Find achievements shared by at least 2 players

    Args:
        unique_achievement (set): Set to store common achievements
        data (dict): Iterable of player data dictionaries
    """
    {unique_achievement.update(achievement for achievement in
                               set(ach for player in data
                                   for ach in player['achievements'])
     if sum(1 for player in data if achievement in player['achievements'])
     >= 2)}


def ft_active_region(active_region: set, data: list) -> None:
    """Collect all unique regions where sessions were played

    Args:
        active_region (set): Set to store unique regions
        data (list): List of session data
    """
    set(active_region.add(session['region']) for session in data)


def ft_average_score(data: list) -> float:
    """Calculate the average score across all sessions

    Args:
        data (list): List of session data with scores

    Returns:
        float: Average score
    """
    return sum(score['score'] for score in data) / len(data)


def ft_top_performer(sessions: list, top_performer: dict) -> None:
    """Find and store the session with the highest score

    Args:
        sessions (list): List of session data
        top_performer (dict): Dictionary to store top performer data
    """
    [top_performer.update(session) for session in sessions
     if session['score'] > top_performer['score']]


def main() -> None:
    """Execute comprehensive game analytics dashboard.

    Performs data analysis on game sessions, player achievements, and game
    modes using list, dictionary, and set comprehensions. Displays metrics
    including high scorers, active players, average scores, and top performer.
    """
    data = set_data()
    high_scorer = []
    doubled_score = []
    active_player = []
    player_score = {}
    player_mode = {}
    achievement_count = {}
    unique_player = set()
    mode = ['ranked', 'competitive', 'casual']

    ft_high_scorer(high_scorer, data['sessions'])
    ft_score_doubled(doubled_score, data['sessions'])
    ft_active_player(active_player, data['players'])

    print("=== Game Analytics Dashboard ===\n")

    print("=== List Comprehension Examples ===")

    print("High scorers (>2000):", sorted(high_scorer))
    print("Scores doubled:", doubled_score)
    print("Active players:", active_player)

    ft_player_score(player_score, data['sessions'])
    ft_player_mode(player_mode, mode, data['sessions'])
    ft_achievement_count(achievement_count, data['players'])

    print("\n=== Dict Comprehension Examples ===")
    print("Player scores:", player_score)
    print("Player modes:", player_mode)
    print("Achievement counts:", achievement_count)

    ft_unique_player(unique_player, data['players'])
    common_achievement = set()
    active_region = set()
    ft_common_achievement(common_achievement,
                          data['players'].values())
    ft_active_region(active_region, data['sessions'])

    print("\n=== Set Comprehension Examples ===")
    print("Unique players:", unique_player)
    print("Common achievements", common_achievement)
    print("Active regions:", active_region)

    average_score = ft_average_score(data['sessions'])

    print("\n=== Combined Analysis ===")
    print("Total player:", len(data['players']))
    print("Total unique achievements:",
          len(data['achievements']))
    print("Average score:", average_score)

    top_performer = {'player': 'None', 'score': 0,
                     'mode': 'None', 'region': 'None'}

    ft_top_performer(data['sessions'], top_performer)

    achvmts = len(data['players']
                  [top_performer['player']]['achievements'])

    print(f"Top performer: {top_performer['player']} "
          f"({top_performer['score']} points, "
          f"{achvmts} achievements)")


if __name__ == '__main__':
    main()
