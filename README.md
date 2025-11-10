# Bing Load Testing with Locust

This repository contains a Locust-based load testing setup for Bing search engine. It simulates user behavior including searches, image searches, and news searches.

## Features

- **Multiple User Behaviors**: Two different user classes simulating various usage patterns
- **Weighted Tasks**: Search queries are more frequent than other actions
- **Realistic Search Queries**: Predefined search terms covering various topics
- **Multiple Endpoints**: Tests homepage, search, images, and news endpoints

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/shuvoooo/bing-load-test.git
cd bing-load-test
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run Locust with web UI:
```bash
locust -f locustfile.py
```

Then open your browser and navigate to `http://localhost:8089`

### Command Line Options

Run without web UI (headless mode):
```bash
locust -f locustfile.py --headless --users 100 --spawn-rate 10 --run-time 60s
```

Parameters:
- `--users`: Total number of simulated users
- `--spawn-rate`: Number of users spawned per second
- `--run-time`: Duration of the test (e.g., 60s, 5m, 1h)
- `--host`: Override the host URL (default is set in the file)

### Advanced Configuration

Run with specific user class:
```bash
locust -f locustfile.py --class-picker BingLoadTestUser
```

Run with custom host:
```bash
locust -f locustfile.py --host https://www.bing.com
```

Generate HTML report:
```bash
locust -f locustfile.py --headless --users 50 --spawn-rate 5 --run-time 2m --html report.html
```

## Test Scenarios

### BingLoadTestUser
- Simulates regular user behavior
- Wait time: 1-5 seconds between actions
- Tasks:
  - Search queries (60% - weight 3)
  - Homepage visits (20% - weight 1)
  - Image searches (20% - weight 1)
  - News searches (20% - weight 1)

### BingWebUser
- Simulates more thoughtful, focused searches
- Wait time: 2-8 seconds between actions
- Generates compound queries like "how to Python", "what is AI"

## Performance Metrics

Locust tracks the following metrics:
- **Response time**: Min, max, average, median
- **Requests per second (RPS)**
- **Failure rate**
- **Number of concurrent users**
- **Request distribution**

## Configuration

You can customize the test by modifying `locustfile.py`:

1. **Add more search queries**: Update the `search_queries` list
2. **Adjust wait times**: Modify the `wait_time` parameter
3. **Change task weights**: Adjust the `@task(n)` decorator values
4. **Add new endpoints**: Create new methods with `@task` decorator

## Example Load Test Scenarios

### Light Load (Testing baseline)
```bash
locust -f locustfile.py --headless --users 10 --spawn-rate 2 --run-time 5m
```

### Medium Load
```bash
locust -f locustfile.py --headless --users 100 --spawn-rate 10 --run-time 10m
```

### Heavy Load (Stress test)
```bash
locust -f locustfile.py --headless --users 1000 --spawn-rate 50 --run-time 15m
```

### Spike Test
```bash
locust -f locustfile.py --headless --users 500 --spawn-rate 100 --run-time 2m
```

## Distributed Testing

For very large load tests, you can run Locust in distributed mode:

**Master node:**
```bash
locust -f locustfile.py --master
```

**Worker nodes:**
```bash
locust -f locustfile.py --worker --master-host=<master-ip>
```

## CI/CD Integration

### GitHub Actions Example

```yaml
name: Load Test

on:
  workflow_dispatch:
    inputs:
      users:
        description: 'Number of users'
        required: true
        default: '100'
      duration:
        description: 'Test duration'
        required: true
        default: '5m'

jobs:
  load-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run Locust
        run: |
          locust -f locustfile.py --headless \
            --users ${{ github.event.inputs.users }} \
            --spawn-rate 10 \
            --run-time ${{ github.event.inputs.duration }} \
            --html report.html
      - name: Upload results
        uses: actions/upload-artifact@v3
        with:
          name: load-test-results
          path: report.html
```

## Important Notes

⚠️ **Disclaimer**: This tool is for educational purposes and testing your own systems. Always ensure you have permission before load testing any website. Unauthorized load testing may be considered a Denial of Service (DoS) attack and is illegal.

- Be respectful of Bing's resources
- Start with small loads and gradually increase
- Monitor the impact of your tests
- Follow Microsoft's Terms of Service

## Troubleshooting

**Issue**: SSL certificate errors
```bash
# Solution: Disable SSL verification (not recommended for production)
# Add to locustfile.py: self.client.verify = False
```

**Issue**: Connection timeouts
```bash
# Solution: Increase timeout in locustfile.py
# Add: self.client.timeout = 30
```

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Resources

- [Locust Documentation](https://docs.locust.io/)
- [Load Testing Best Practices](https://docs.locust.io/en/stable/writing-a-locustfile.html)
- [Performance Testing Guidelines](https://learn.microsoft.com/en-us/azure/architecture/best-practices/performance-testing)