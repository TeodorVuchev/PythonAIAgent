A Project that showcases utilization of AI models for functional use

The model has a static System message that gives it knowledge of several available functions in the codebase: 
- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

An execution of the root directory main.py along with a prompt argument and an optional "--verbose" flag (for per tool execution breakdown) will have the the set AI Agent utilize the available
functions in an attempt to solve the request. Each round the Agent uses its Tools calls to execute the function it reasons as needed, once a loop without a tool entry happens (the Agent has deemed none of the available functions
need to be called anymore) the final content response is printed to the console.

The AI Agent is not given the working directory for the function execution, it is hardcoded to ensure changes are made only inside the designated space.
