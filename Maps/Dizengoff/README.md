# Dizengoff walking test

Map data © OpenStreetMap contributors, available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). [Attribution and source](https://www.openstreetmap.org/copyright). Retain the attribution in the game's credits when distributing the level.

The GLB uses metres and contains one mesh with four materials. Street widths, sidewalk widths and fallback building heights are estimates. The square is a simplified blockout. The OSM snapshot and build script are alongside the model. To regenerate, run `python build.py` with Shapely 2.1 installed.

## Integration in ThirdPersonTrial

1. Import Dizengoff.glb as a static mesh in the Content Browser. Preserve its scale and pivot. In the Static Mesh Editor set Collision Complexity to Use Complex Collision As Simple and save.
2. Create a new Basic level. Remove the default floor, retain the lighting, and place the mesh at world origin with unit scale and BlockAll collision.
3. Put a single Player Start at (0, 0, 130) cm. Use the same GameMode as the working Third Person level. Save the new level as DizengoffTrial.
4. Test spawning, walking on the pavement, crossing a road and blocking against buildings in Play. Set the new Game Default Map and include it in the packaged maps before producing a new executable.
