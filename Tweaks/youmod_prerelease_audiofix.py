from pathlib import Path


def replace_once(path, old, new):
    p = Path(path)
    s = p.read_text()
    if s.count(old) != 1:
        raise SystemExit(f"expected exactly one block in {path}: {old[:60]!r}")
    p.write_text(s.replace(old, new, 1))


replace_once(
    "YouMod/Files/Player.x",
    "    if (!availableTracks || availableTracks.count == 0) return;\n    BOOL ignoreDubbed",
    "    if (!availableTracks || availableTracks.count <= 1) return;\n    BOOL ignoreDubbed",
)

replace_once(
    "YouMod/Files/Player.x",
    "    if (matchedTrack) [switchController switchToAudioTrack:matchedTrack source:0];",
    "    if (matchedTrack && ![matchedTrack isAutoDubbed] && !matchedTrack.audioIsDefault)\n"
    "        [switchController switchToAudioTrack:matchedTrack source:0];",
)

replace_once(
    "YouMod/Files/Settings.x",
    "        ForwardSeconds: @10.0\n    }];",
    "        ForwardSeconds: @10.0,\n        AudioTrack: @1,\n        NoDubbedAudioTrack: @YES\n    }];",
)
