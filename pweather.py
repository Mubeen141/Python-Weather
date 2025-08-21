import python_weather
import asyncio
import os


async def getweather() -> None:
    # declare the client. the measuring unit used defaults to the imperial system (Fahrenheit, mph, etc.)
    async with python_weather.Client(unit=python_weather.METRIC) as client:
        # fetch a weather forecast from a city
        weather = await client.get('Islamabad')

        # Print the current day's forecast temperature
        print(f"Current Temperature in {weather.location} ({weather.country}): {weather.temperature}°C - {weather.description}")

        # Get the weather forecast for a few days
        for daily in weather.daily_forecasts:
            print(f"Date: {daily.date}")
            print(f"  Temperature: {daily.temperature}°C ")
            # Remove description line to avoid error
            print(f"  Description: {daily.sunrise}")
            print("  Hourly Forecasts:")

            # Hourly forecasts
            for hourly in daily.hourly_forecasts:
                print(f"    {hourly.time.strftime('%I:%M %p')} - Temp: {hourly.temperature}°C , {hourly.description}")

            print("-" * 40)  # Separator for each day

if __name__ == '__main__':
    # For Windows compatibility with asyncio event loop policy
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    asyncio.run(getweather())
