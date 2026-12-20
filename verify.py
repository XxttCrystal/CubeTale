"""Check the two CubeTale exports against the pinned project manifest. Python 3.11+."""
import hashlib
import json
import tomllib
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "Core" / "build"
MANIFEST = json.loads((ROOT / "mods.json").read_text(encoding="utf-8"))


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def check_dossiers(jar, namespace):
    # Older Rescue builds use the same version and filename. Check the actual selection text.
    passives = {
        "ice_emoji": ("frost_edge", "frost_ward", "ice_immunity"),
        "stariver": ("rotation", "guard", "stances", "melee"),
        "white_mage": ("last_stand", "afterimage", "analysis"),
    }
    prefix = f"character.{namespace}."
    for locale in ("zh_cn", "en_us"):
        texts = json.loads(jar.read(f"assets/{namespace}/lang/{locale}.json"))
        keys = [prefix + "skills"]
        for role, entries in passives.items():
            keys.append(f"{prefix}{role}.description")
            for entry in entries:
                key = f"{prefix}{role}.{entry}"
                keys.extend((key, key + ".title"))
        for key in keys:
            check(texts.get(key, "").strip(), f"Missing character selection text in {locale}: {key}")


def verify(folder, minimal):
    expected = {item["filename"]: item for item in MANIFEST["artifacts"]
                if not minimal or item["minimum"]}
    actual = {file.name for file in folder.glob("*.jar")}
    check(len(expected) == (7 if minimal else 12), "Invalid manifest size")
    check(actual == set(expected), f"{folder}: missing {expected.keys() - actual}, extra {actual - expected.keys()}")
    for name, item in expected.items():
        path = folder / name
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if minimal:
            full_copy = BUILD / "mods_all_needed" / name
            check(digest == hashlib.sha256(full_copy.read_bytes()).hexdigest(), f"Profile mismatch: {name}")
        with ZipFile(path) as jar:
            check(jar.testzip() is None, f"CRC failure: {name}")
            if "sha256" in item:
                check(digest == item["sha256"], f"Unexpected third-party digest: {name}")
                continue
            license_text = jar.read("META-INF/LICENSE").decode().splitlines()
            check(license_text == (ROOT / "LICENSE").read_text(encoding="utf-8").splitlines(), f"License mismatch: {name}")
            if item["id"] == "early-window":
                check(b"FMLModType: LIBRARY" in jar.read("META-INF/MANIFEST.MF"), name)
                for service, impl in [("ImmediateWindowProvider", "RescueEarlyWindow"),
                                      ("GraphicsBootstrapper", "StartupBootstrapper")]:
                    path = "META-INF/services/net.neoforged.neoforgespi.earlywindow." + service
                    cls = "com.xxttcrystal.rescue.boot." + impl
                    check(jar.read(path).decode().strip() == cls and cls.replace(".", "/") + ".class" in jar.namelist(),
                          f"Missing startup service: {service}")
                continue
            meta = tomllib.loads(jar.read("META-INF/neoforge.mods.toml").decode())
            mod = meta["mods"][0]
            check(meta["license"] == "MIT" and mod["modId"] == item["id"]
                  and mod["version"] == item["version"], f"Metadata mismatch: {name}")
            check(not any("_smoke/" in key or "_debug/" in key for key in jar.namelist()), name)
            if item["id"] == "cube_tale_dimensional_rescue":
                namespace = item["id"]
                check_dossiers(jar, namespace)
                root = f"com/xxttcrystal/{namespace}/"
                for part in ("worldgen/SkyGenerator", "worldgen/PhaseBlocks", "client/PhaseSky",
                             "client/menu/PixelFracture", "client/menu/WorldFracture"):
                    check(root + part + ".class" in jar.namelist(), f"Missing world component: {part}")
                preset = json.loads(jar.read(f"data/{namespace}/worldgen/world_preset/transcendence.json"))
                check(set(preset["dimensions"]) == {"minecraft:overworld", "minecraft:the_end"}, "Unexpected dimensions")
                for phase in ("ice", "fire"):
                    for block in ("sand", "sandstone", "grass", "dirt", "pine_log", "pine_leaves"):
                        state = f"{phase}_{block}"
                        check(f"assets/{namespace}/blockstates/{state}.json" in jar.namelist(), state)
                        check(f"data/{namespace}/loot_table/blocks/{state}.json" in jar.namelist(), state)
            if item["id"] == "cube_magic_content":
                credits = jar.read("assets/cube_magic_content/sounds/spell/credits.txt")
                check(b"Frank Wen" in credits and b"CC BY 3.0" in credits, "Missing sample attribution")
    print(f"{folder.name}: {len(expected)} JARs OK")


if __name__ == "__main__":
    verify(BUILD / "mods_all_needed", False)
    verify(BUILD / "mods_minimum", True)
