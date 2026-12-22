# Weather & Environmental Effects — Asset Manifest

## Source archive assets

No dedicated rain, snowfall, fog, mist, storm, lightning, or weather-effect models/textures have been confirmed in the inspected archives. Do not invent source filenames or imply these effects already exist as imported assets.

Existing environment references that may be used alongside native effects:
- `EA03_Nature_Tree_02b.glb` — tree environment reference.
- `EA03_Nature_Bush_03a.glb` — vegetation environment reference.
- `Texture/Grass_Texture.png` — ground/grass surface source.
- `Texture/Flower_Grass.png` — flowering grass/ground-cover source.
- `Texture/Flower_Grass_NM.png` — normal-map companion for the flowering grass texture.

These are environment assets, not weather-effect assets. Their presence in the archive does not prove Studio import or runtime configuration.

## Roblox-native implementation inventory

| Effect | Exact Roblox instance/system | Intended role |
|---|---|---|
| Rain | `ParticleEmitter` + `Attachment` | Bounded falling rain around active play space |
| Snow | `ParticleEmitter` + `Attachment` | Soft flakes with varied drift and density |
| Local mist | `ParticleEmitter` + `Attachment` | Sparse low-lying mist near selected terrain |
| Global haze | `Atmosphere` under `Lighting` | Distance haze and atmospheric visibility |
| Clouds | `Clouds` under `Terrain` | Broad cloud cover |
| Wind | `Workspace.GlobalWind` | Wind direction and strength |
| Wind response | `ParticleEmitter` wind properties | Rain/snow drift response |
| Ambience | `Sound` via `SoundService` or controlled emitters | Rain, wind, and distant thunder |
| Mood | `Lighting` and restrained post-processing | Overcast and storm lighting transitions |
| Snow ground | `Terrain` materials | Regionally appropriate snow surfaces |

## Implementation limits
- These are Roblox-native systems to be created/configured by Codex; they are not pre-existing files in the asset archive.
- Do not claim a sound file, skybox, particle texture, or weather model exists unless it is separately found and verified.
- Use built-in particle appearance or a documented original texture only after checking current Roblox support and import requirements.
- Avoid giant world-spanning emitters, global snow overlays, excessive transparent particles, and rapid lightning flashes.
- Verify every property, parenting requirement, transition, and performance result in Roblox Studio.
