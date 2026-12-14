# Strand Support


[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Amazon Bedrock](https://img.shields.io/badge/Amazon%20Bedrock-AgentCore-FF9900.svg)](https://aws.amazon.com/bedrock/)
[![Model](https://img.shields.io/badge/LLM-Amazon%20Nova%202%20Lite-232F3E.svg)](https://aws.amazon.com/bedrock/nova/)
[![Architecture](https://img.shields.io/badge/Architecture-Event--Driven%20MCP-green.svg)](#system-architecture)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

I built this support agent around a common follow-up question. If a customer asks about a pair of headphones and then asks “Can I return them?”, the agent needs to identify the product and look up the right policy. For a later conversation, it may also need to remember preferences like low latency for gaming.

## System architecture

The Streamlit app signs customers in with Cognito and sends messages to AgentCore Runtime. The Strands agent uses Amazon Nova 2 Lite to decide which tools to call.

<p align="center">
  <img src="images/architecture_phase6_streamlit.png" alt="End-to-End Architecture" width="95%"/>
</p>

### Where the agent gets its answers

- Product details and return policies come from local Python tools.
- Technical support uses a Bedrock knowledge base. Web search and warranty lookup run through AgentCore Gateway over MCP.
- AgentCore Memory keeps customer context across conversations. CloudWatch traces help distinguish a slow model response from a slow tool call.

## Notebooks

The system was built across six structured phases, each addressing a core layer of agentic software engineering:

| Phase | Title | Notebook | Key Objectives & Deliverables |
|:---:|:---|:---|:---|
| **01** | **Agent Prototype** | [`01_agent_prototype.ipynb`](notebooks/01_agent_prototype.ipynb) | Built core Strands agent with Amazon Nova 2 Lite, local tool calling (returns, specifications), and Knowledge Base RAG integration. |
| **02** | **Memory Persistence** | [`02_agentcore_memory.ipynb`](notebooks/02_agentcore_memory.ipynb) | Integrated Bedrock AgentCore Memory via lifecycle hooks (`MessageAddedEvent`, `AfterInvocationEvent`) to capture preferences and semantic facts across sessions. |
| **03** | **Gateway & MCP Tools** | [`03_agentcore_gateway.ipynb`](notebooks/03_agentcore_gateway.ipynb) | Decoupled local tools into serverless Lambda targets behind Bedrock AgentCore Gateway; integrated OpenAPI specifications and Cedar policy enforcement. |
| **04** | **AgentCore Runtime** | [`04_agentcore_runtime.ipynb`](notebooks/04_agentcore_runtime.ipynb) | Containerized agent application with `BedrockAgentCoreApp`, configured ECR deployment, and integrated AWS OpenTelemetry tracing. |
| **05** | **Agent Evaluations** | [`05_agentcore_evals.ipynb`](notebooks/05_agentcore_evals.ipynb) | Designed automated evaluation pipelines using AgentCore Evaluations to track response accuracy, hallucination rate, and helpfulness metrics. |
| **06** | **Frontend Application** | [`06_frontend_integration.ipynb`](notebooks/06_frontend_integration.ipynb) | Built and deployed a full-featured Streamlit customer support portal with Cognito authentication and streaming SSE agent responses. |

### Advanced Extensions
- **[OAuth2 3LO Identity Deep Dive](notebooks/deepdive_identity_oauth.ipynb)**: Implemented AgentCore Identity provider integration with 3-legged OAuth flows to allow the agent to manage Google Calendar events on behalf of authenticated users.
- **[CloudWatch GenAI Observability](notebooks/deepdive_cloudwatch_observability.ipynb)**: Configured deep tracing, token consumption tracking, and latency analytics using AWS OpenTelemetry Python distro and CloudWatch GenAI dashboards.

---

## Repository Structure

```
strand-agents/
├── src/                                  # Modular core Python package
│   ├── __init__.py                       # Package exports
│   ├── agent.py                          # Agent system prompts, definitions & local tools
│   ├── memory.py                         # Bedrock AgentCore Memory hooks & persistence strategies
│   ├── runtime.py                        # AgentCore Runtime server entrypoint & MCP gateway client
│   └── utils.py                          # AWS SSM, IAM, Cognito & Bedrock helper utilities
├── frontend/                             # Streamlit web application
│   ├── main.py                           # Application entrypoint with Cognito authentication
│   ├── chat.py                           # Chat session state manager & SSE streaming client
│   ├── chat_utils.py                     # Markdown formatter & UI helpers
│   ├── sagemaker_helper.py               # SageMaker proxy URL generator
│   └── requirements.txt                  # Frontend-specific dependencies
├── infrastructure/                       # Infrastructure as Code (CloudFormation & Lambdas)
│   ├── templates/
│   │   ├── cognito.yaml                  # Cognito User Pool, App Clients & Resource Servers
│   │   └── infrastructure.yaml           # DynamoDB, Lambda execution roles, and Bedrock Knowledge Base
│   └── lambda/
│       ├── api_spec.json                 # OpenAPI specification for Gateway microservice tools
│       └── python/
│           ├── check_warranty.py         # Warranty lookup & validation Lambda
│           ├── web_search.py             # DuckDuckGo live web search tool
│           ├── lambda_function.py        # Gateway Lambda dispatcher
│           └── ddgs-layer.zip            # Lambda dependency layer
├── notebooks/                            # Phase-by-phase implementation notebooks
│   ├── 01_agent_prototype.ipynb          # Phase 1: Local prototype
│   ├── 02_agentcore_memory.ipynb         # Phase 2: Memory integration
│   ├── 03_agentcore_gateway.ipynb        # Phase 3: AgentCore Gateway & MCP
│   ├── 04_agentcore_runtime.ipynb        # Phase 4: AgentCore Runtime deployment
│   ├── 05_agentcore_evals.ipynb          # Phase 5: Evaluation pipelines
│   ├── 06_frontend_integration.ipynb     # Phase 6: Web UI integration
│   ├── 07_teardown_cleanup.ipynb         # Automated resource teardown
│   ├── deepdive_identity_oauth.ipynb     # Deep dive: 3LO OAuth Calendar integration
│   └── deepdive_cloudwatch_observability.ipynb # Deep dive: OTEL tracing & metrics
├── scripts/                              # Automation & setup scripts
│   ├── deploy_prereqs.ps1                # PowerShell infrastructure deployment script
│   ├── deploy_prereqs.sh                 # Shell infrastructure deployment script
│   ├── list_parameters.sh                # SSM parameter inspection script
│   └── cleanup.sh                        # Teardown automation script
├── images/                               # Architecture diagrams & walkthrough visuals
├── requirements.txt                      # Project-wide core Python dependencies
└── README.md
```

---

## Getting Started

### 1. Prerequisites
- **AWS Account** with access to Amazon Bedrock models (`global.amazon.nova-2-lite-v1:0` enabled under Bedrock Model Access).
- **Python 3.10+** installed locally or on an Amazon SageMaker Studio instance.
- **AWS CLI** installed and configured (`aws configure`).
- IAM credentials with permissions for CloudFormation, Lambda, Cognito, DynamoDB, SSM, and Bedrock.

### 2. Install Dependencies

```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Deploy Backing Infrastructure

Deploy the required CloudFormation stacks (Cognito User Pools, Lambda tools, DynamoDB tables, and Bedrock Knowledge Base):

**On Windows (PowerShell):**
```powershell
pwsh ./scripts/deploy_prereqs.ps1
```

**On Linux / macOS:**
```bash
chmod +x ./scripts/deploy_prereqs.sh
./scripts/deploy_prereqs.sh
```

### 4. Run Implementation Notebooks

Step through the engineering phases sequentially:
1. Open [`notebooks/01_agent_prototype.ipynb`](notebooks/01_agent_prototype.ipynb) to test the agent locally.
2. Progress through `02` (Memory), `03` (Gateway), `04` (Runtime Deployment), and `05` (Evaluations).
3. Run `06_frontend_integration.ipynb` to link the deployed runtime with the UI.

### 5. Launch the Streamlit Frontend

```bash
cd frontend
pip install -r requirements.txt
streamlit run main.py
```

Log in with your configured Cognito user credentials to interact with your live support assistant.

---

## Core Technologies & Standards

- **[Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/)**: Managed services for running agents and connecting tools.
- **[Strands Agents](https://github.com/awslabs/strands-agents)**: Lightweight agentic framework with native tool use and extensible lifecycle event hooks.
- **[Model Context Protocol (MCP)](https://modelcontextprotocol.io/)**: Open protocol for secure bidirectional tool invocation.
- **[OpenTelemetry](https://opentelemetry.io/)**: CloudWatch GenAI distributed trace emission.
- **[Amazon Cognito](https://aws.amazon.com/cognito/)**: JWT-based identity and resource server protection.

---

## Teardown

To tear down all provisioned cloud resources and avoid ongoing AWS charges:

```bash
chmod +x ./scripts/cleanup.sh
./scripts/cleanup.sh
```
Or execute the automated teardown notebook: [`notebooks/07_teardown_cleanup.ipynb`](notebooks/07_teardown_cleanup.ipynb).
