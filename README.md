# Final AWS Cloud Deployment Project — Serverless Cloud Operations Portal

- **Intern:** Sujal Pandey (`CDS/INT/2026/26110569`) — Codomax Digital Solutions (AWS Cloud & DevOps Track)
- **Live Application URL:** http://sujal-pandey-codomax-portfolio-2026.s3-website.ap-south-1.amazonaws.com
- **Demo Video:** [Watch Project Walkthrough](./demo.mp4) *(update path/URL to your uploaded video)*

## AWS Services Used (4 Services)
1. **Amazon S3:** Hosts the static HTML/JS frontend (`sujal-pandey-codomax-portfolio-2026`) with public-read Bucket Policy (`s3:GetObject`).
2. **Amazon API Gateway:** Exposes a secure HTTPS `HTTP API` endpoint (`ap-south-1`) with CORS configured for browser requests.
3. **AWS Lambda:** Executes Python 3.12 backend logic (`codomax-serverless-api`) on demand with zero server provisioning.
4. **AWS IAM & Amazon CloudWatch:** Enforces least-privilege IAM execution roles (`AWSLambdaBasicExecutionRole`) and streams real-time invocation logs to CloudWatch Logs.

## AWS Architecture Diagram
```text
[End User Browser]
       |  HTTP GET (Frontend)
       v
[Amazon S3 Bucket: Static Website Hosting]
       |  HTTPS Fetch (CORS Enabled)
       v
[Amazon API Gateway: HTTP API Endpoint]
       |  Invoke Event
       v
[AWS Lambda: Python 3.12 Function] ---> [AWS IAM Execution Role (Least Privilege)]
       |
       v
[Amazon CloudWatch Logs (Monitoring & Telemetry)]
