clothing_recommendation_schema = {
    "name": "build_clothing_recommendation_prompt",
    "description": "Provides personalized clothing recommendations based on current weather conditions. If the user specifies a location/city, use it as a parameter to get location-specific weather data and tailored clothing suggestions. If no location is provided, give general clothing advice without the city parameter.",
    "parameters": {
        "type": "object",
        "properties": {
            "city":{
            "type": "string",
            "description": "The name of the city/province to get the weather and clothing suggestions for. Only provide the main city or province name, not district names."
            }
        },
    }
}

weather_schema = {
    "name": "build_weather_prompt",
    "description": "If the user specifies a location/city, use it as a parameter to get location-specific weather data. If no location is provided, call the function without the city parameter.",
    "parameters": {
        "type": "object",
        "properties": {
            "city":{
            "type": "string",
            "description": "The name of the city/province to get the weather. Only provide the main city or province name, not district names."
            }
        },
    }
}

location_schema = {
    "name": "build_location_prompt",
    "description": "Returns the user's location information such as city and country.",
    "parameters": {
        "type": "object",
        "properties": {}
    }
}

quote_schema = {
    "name": "build_quote_prompt",
    "description": "Sends a motivational quote to the user.",
    "parameters": {
        "type": "object",
        "properties": {}
    }
}

capabilities_schema = {
    "name": "build_capabilities_prompt",
    "description": "Use this when the user asks about the bot's identity, capabilities, purpose, or what it can do. Triggers on questions like: 'who are you?', 'what can you do?', 'what are your functions?', 'senin görevin ne?', 'fonksiyonların neler?', 'özelliklerin neler?'.",
    "parameters": {
        "type": "object",
        "properties": {}
    }
}

packing_schema = {
    "name": "build_packing_prompt",
    "description": "Builds a packing list for a trip using the multi-day forecast of the destination. Use this when the user is travelling or asks what to pack, e.g. 'I'm going to London for 3 days on Friday, what should I pack?', 'Bavuluma ne koyayım?'.",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "The destination city. Only provide the main city or province name, not district names."
            },
            "start_date": {
                "type": "string",
                "description": "First day of the trip as YYYY-MM-DD, resolved from today's date. Omit if the user did not say when they leave."
            },
            "days": {
                "type": "integer",
                "description": "Length of the trip in days. Omit if the user did not say."
            }
        },
    }
}

tool_schemas = [clothing_recommendation_schema, weather_schema, packing_schema, location_schema, quote_schema, capabilities_schema]