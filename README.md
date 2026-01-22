# TOON - JSON Conversion MCP Server

Token-Oriented Object Notation is a compact, human-readable encoding of the JSON data model that minimizes tokens and makes structure easy for models to follow. It's intended for LLM input as a drop-in, lossless representation of your existing JSON.


## Features

This server exposes two core tools to MCP clients (specifically tested with Gemini CLI):

* **`json_to_toon`**: Converts JSON strings into TOON format to save tokens.
* **`toon_to_json`**: Converts TOON formatted text back into standard JSON.


## Example:

Reference: https://github.com/toon-format/toon

JSON:

```json
{
  "context": {
    "task": "Our favorite hikes together",
    "location": "Boulder",
    "season": "spring_2025"
  },
  "friends": [
    "ana",
    "luis",
    "sam"
  ],
  "hikes": [
    {
      "id": 1,
      "name": "Blue Lake Trail",
      "distanceKm": 7.5,
      "elevationGain": 320,
      "companion": "ana",
      "wasSunny": true
    },
    {
      "id": 2,
      "name": "Ridge Overlook",
      "distanceKm": 9.2,
      "elevationGain": 540,
      "companion": "luis",
      "wasSunny": false
    },
    {
      "id": 3,
      "name": "Wildflower Loop",
      "distanceKm": 5.1,
      "elevationGain": 180,
      "companion": "sam",
      "wasSunny": true
    }
  ],
  "places": [
    {
      "swiss": [
        {
          "id": "Zermatt"
        },
        {
          "id": "Mount Titlis"
        }
      ]
    },
    {
      "france": [
        {
          "id": "Mont Blanc"
        },
        {
          "id": "Pyrenees"
        }
      ]
    }
  ]
}
```

To TOON:

```toon
context:
  task: Our favorite hikes together
  location: Boulder
  season: spring_2025
friends[3]: ana,luis,sam
hikes[3]{id,name,distanceKm,elevationGain,companion,wasSunny}:
  1,Blue Lake Trail,7.5,320,ana,true
  2,Ridge Overlook,9.2,540,luis,false
  3,Wildflower Loop,5.1,180,sam,true
places[2]:
  - swiss[2]{id}:
      Zermatt
      Mount Titlis
  - france[2]{id}:
      Mont Blanc
      Pyrenees
```

## TOON MCP Server


```json
    {
      "mcpServers": {
        "toon": {
          "command": "npx",
          "args": ["-y", "git+https://github.com/arindam-b/toon-json-conversion-mcp.git"]
        }
      }
    }
```
