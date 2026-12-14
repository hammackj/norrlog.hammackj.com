#!/usr/bin/env python3
"""Write a made-up EverQuest Legends log for the site's screenshots.

Tharn, a level 47 SHM/WAR/CLR, groups in Kaesora with a tank, a rogue, a
paladin, a monk and a pet. Nothing in it comes from a real character.

  screenshot-log.py history <log>   ~2 hours of past fights, ending a minute ago
  screenshot-log.py live <log>      one long fight appended in real time

See "Retaking the screenshots" in the README.
"""
import random, sys, time
from datetime import datetime, timedelta

ME, TANK, ROGUE, PET = "Tharn", "Brundar", "Ilyssa", "Gabober"
PAL, MONK = "Mirela", "Orrin"
ZONE = "Kaesora"
MOBS = ["a wan ghoul knight", "a reclusive ghoul magus", "a lesser mummy",
        "a skeleton", "a bat", "a ghoul ritualist", "a ghoul executioner",
        "a decaying skeleton"]
BOSS = "Xalgoz"

def stamp(t):
    return t.strftime("[%a %b %d %H:%M:%S %Y] ")

def cap(s):
    return s[0].upper() + s[1:]

def fight_lines(mob, secs, rng, live=False):
    """(offset seconds, text) pairs for one fight."""
    out = []
    M = cap(mob)
    if rng.random() < .3:
        out.append((0, f"{ROGUE} tells the group, 'Incoming {mob}!'"))
    out.append((1, "You begin casting Turgur's Insects."))
    out.append((4, f"{M} yawns."))
    out.append((5, "You begin casting Envenomed Bolt."))
    out.append((7, f"You hit {mob} for {rng.randint(340,420)} points of poison damage by Envenomed Bolt."))
    out.append((7, f"{M} has been poisoned."))
    out.append((9, "You begin casting Malosini."))
    out.append((11, f"{M} looks very uncomfortable."))
    for s in range(1, secs):
        if live and s % 30 == 5 and s > 5:
            out.append((s, "You begin casting Envenomed Bolt."))
            out.append((s + 2, f"You hit {mob} for {rng.randint(340,420)} points of poison damage by Envenomed Bolt."))
            out.append((s + 2, f"{M} has been poisoned."))
        if s % 3 == 0:
            d = rng.randint(80, 190); crit = rng.random() < .12
            out.append((s, f"{TANK} slashes {mob} for {int(d*(1.6 if crit else 1))} points of damage." + (" (Critical)" if crit else "")))
        if s % 4 == 1:
            out.append((s, f"{TANK} kicks {mob} for {rng.randint(30,70)} points of damage."))
        if s % 5 == 2:
            out.append((s, f"{ROGUE} backstabs {mob} for {rng.randint(220,560)} points of damage."))
        if s % 2 == 0:
            out.append((s, f"{ROGUE} pierces {mob} for {rng.randint(40,110)} points of damage."))
        if s % 3 == 2:
            out.append((s, f"{PAL} crushes {mob} for {rng.randint(50,140)} points of damage."))
        if s % 2 == 1:
            out.append((s, f"{MONK} punches {mob} for {rng.randint(40,120)} points of damage."))
        if s % 6 == 4:
            out.append((s, f"{MONK} kicks {mob} for {rng.randint(90,210)} points of damage."))
        if s % 3 == 1:
            out.append((s, f"{PET} bites {mob} for {rng.randint(25,70)} points of damage."))
        if s % 4 == 3:
            crit = rng.random() < .1
            out.append((s, f"You crush {mob} for {rng.randint(35,75)*(2 if crit else 1)} points of damage." + (" (Critical)" if crit else "")))
        if s >= 13 and s % 6 == 1:
            crit = rng.random() < .15
            out.append((s, f"{M} has taken {rng.randint(85,100)*(2 if crit else 1)} damage from your Envenomed Bolt." + (" (Critical)" if crit else "")))
        if s % 3 == 2:
            out.append((s, f"{M} hits {TANK} for {rng.randint(60,160)} points of damage."))
        elif s % 7 == 0:
            out.append((s, f"{M} hits YOU for {rng.randint(40,110)} points of damage."))
        elif s % 5 == 0:
            out.append((s, f"{M} tries to hit {TANK}, but {TANK} parries!"))
        if s % 9 == 4:
            out.append((s, "You begin casting Kragg's Mending."))
            out.append((s + 1, f"You healed {TANK} for {rng.randint(520,760)} hit points by Kragg's Mending."))
        if s == secs // 2 and rng.random() < .5:
            out.append((s, f"You healed {ME} for {rng.randint(300,420)} hit points by Kragg's Mending."))
    if not live:
        who = rng.choice([TANK, ROGUE, None])
        out.append((secs, f"You have slain {mob}!" if who is None else f"{M} has been slain by {who}!"))
    out.sort(key=lambda x: x[0])
    return out

def preamble(t):
    return [
        (t, "Welcome to EverQuest Legends!"),
        (t, "Channels: 1=General(412), 2=Shaman(37)"),
        (t, f"You have entered {ZONE}."),
        (t + timedelta(seconds=4), f"[47 SHM/WAR/CLR] {ME} (Barbarian)  ZONE: {ZONE} (kaesora)  "),
        (t + timedelta(seconds=8), "You begin casting Talisman of Altuna."),
        (t + timedelta(seconds=11), "You feel tough."),
        (t + timedelta(seconds=13), "You begin casting Celerity."),
        (t + timedelta(seconds=16), "You feel much faster."),
        (t + timedelta(seconds=18), "You begin casting Spirit of the Howler."),
        (t + timedelta(seconds=22), f"{PET} says, 'My leader is {ME}.'"),
        (t + timedelta(seconds=24), f"{TANK} is surrounded by a brief lupine aura."),
    ]

def history(path):
    rng = random.Random(47)
    now = datetime.now()
    t = now - timedelta(hours=2, minutes=10)
    lines = preamble(t)
    t += timedelta(seconds=40)
    n = 0
    while t < now - timedelta(minutes=3):
        mob = BOSS if n == 17 else rng.choice(MOBS)
        secs = rng.randint(70, 110) if mob == BOSS else rng.randint(14, 42)
        for off, text in fight_lines(mob, secs, rng):
            lines.append((t + timedelta(seconds=off), text))
        t += timedelta(seconds=secs + rng.randint(25, 120))
        n += 1
        if n % 8 == 0:
            lines.append((t, "You begin casting Talisman of Altuna."))
            lines.append((t + timedelta(seconds=3), "You feel tough."))
            t += timedelta(seconds=10)
    with open(path, "w") as f:
        for ts, text in lines:
            f.write(stamp(ts) + text + "\n")
    print(f"{n} fights, {len(lines)} lines")

def live(path, mob="a reclusive ghoul magus", secs=600):
    rng = random.Random(7)
    start = time.time()
    buffs = [(0, "You begin casting Talisman of Altuna."), (3, "You feel tough."),
             (4, "You begin casting Celerity."), (7, "You feel much faster."),
             (8, "You begin casting Spirit of Wolf."), (11, "You feel the spirit of wolf enter you."),
             (12, "You begin casting Inner Fire."), (14, "You feel your body pulse with energy."),
             (15, "You begin casting Regrowth."), (18, f"{TANK} begins to regenerate.")]
    pending = buffs + [(o + 20, t) for o, t in fight_lines(mob, secs, rng, live=True)]
    with open(path, "a") as f:
        for off, text in pending:
            while time.time() - start < off:
                time.sleep(0.2)
            f.write(stamp(datetime.now()) + text + "\n")
            f.flush()

if __name__ == "__main__":
    {"history": history, "live": live}[sys.argv[1]](sys.argv[2])
