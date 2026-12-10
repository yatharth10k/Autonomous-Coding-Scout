#Week 5: Final Coding agent


#CONTENT(in project):
1) This submission contains the complete Week 5 version of 'Code Scout', an autonomous coding agent capable of repository exploration, planning,    verification, reusable skills, and GitHub MCP integration.
2) the following functions are fully implemented:
    - read_file
    - write_file
    - edit_file
    - list_files
    - grep
    - list_definitions
    - resolve_path
    - add_todo
    - get_todos
    - mark_todo
    - list_skills
    - load_skill
3) the entire project is divided in folder as:
    - tools/: exec.py, files.py, plan.py, search.py, skills.py
    - sessions.py
    - agent.py
    - readme.md
    - mcp_manager




#ARCHITECTURE:
    - agent.py: Main agent loop, tool dispatch, verification workflow, aka the brain of system.
    - sessions.py: Creates, loads and saves sessions
    - tools/files.py: Contains the read_file, write_file, edit_file, list_files functions
    - tools/search.py: Repo search and Python definition discovery
    - tools/exec.py: runs commands, checks for read_only or destructive manages user input on warnings
    - tools/plan.py: Todo management and verification logic
    - tools/skills.py: Contains scan_skill, list_skills, load_skill function, also has the AVAILABLE_SKILLS dictionary.
    - mcp_manager.py: All the wiring for connecting, loading, using mcp tools.
    - tools_schema.py: Contains the tool schema for functions




#FEATURES:
    Week_5:
        1) Has access to any external MCP server and can call and use it's tools. The servers details can be defined in the config.json file.
        2) Has access to skills, skills can be easily added and given to the model just by adding another skill_name/SKILL.md file in the 'skills' folder.
        3) Or even better, you want to add a skill? just describe the model the skill and ask it to create a new skill, the model itself writes a fully functional skill which it can later use for other tasks! 
        4) The model can perform complex tasks without any human guidance.
        5) '/mcp list' command which gives the list of connected MCP servers, their name and the number of tools they offer.
    
    Was already in week_4:
        1) Can search the entire repository using grep()
        2) Can search for any function, class, async function in any file using list_definitions()
        3) It can write, edit, read, create files, debug code and find errors in programs
        4) repository search using grep
        5) Python definions search using the AST module
        6) requires user approval for destructive actions, it does not by itself make changes such as e.g git push etc. by itself it gives user a warning and ask user for confirmation
        7) The model creates a todo list for complex tasks, it works to complete a todo, then uses run_command to verify, if only the exit_code==0, then proceeds to mark the todo as complete and moves to the next todo
        8) It displays used tools as it works in the agent loop, which helps in debugging and also confirms the tool the agents uses are in systematic way.
        9) The model does not wastes time on using tools unnecassarily if the prompt given by user is simple and be done without tool usage.
        10) If the todo list is completely marked, the model returns final message for the user saying it completed it's job.
        11) Saves and can load older sessions.




#AGENT WORKFLOW:
    - Receive a user request.
    - Create a todo list for non-trivial tasks.
    - Search the repository when necessary.
    - Read only relevant files.
    - Edit or create files.
    - Verify changes using shell commands.
    - Mark todos complete only after successful verification.
    - Successful verification is only when agent loop receives exit_code==0 from run_command()
    - Produce a concise final summary.


#SKILLS:
    # WORKFLOW:
        - The agent uses the scan_skills() function(in tools/skills.py), which fills the AVAILABLE_SKILLS dict, only with the skill name and description
        - The model only gets reads the AVAILABLE_SKILLS dict(scan_skills is called in __init__ in agent loop), therefore it gets only the frontmatter(inside "---" block) of all skills, i.e the name and description of the skill. this reduces the size of prompt greatly, reducing token usage.
        - Later if the AI wants to use a skill, it uses list_skills() to fetch available skills.
        - The model then chooses the relevant skill and gets all the information about it using load_skill, load_skill reads the entire SKILL.md and lists other files in the folder, then returns a dict containing content, files.
    # Available skills:
        - commit: Runs verification, stages changes, and creates a conventional commit.
        - create_skill: gives instruction on how to make a new skill, where to make it, how to locate the directory where to make it, what to name it, the YAML formatting, how to follow the workflow, also to verify the skill using read-only commands. It also tells the model to read a available skill to understant it's format.
        - debug_python: THIS SKILL IS MADE ENTIRELY BY THE MODEL USING 'create_skill', only by giving a simple prompt. It is an example that create_skill is capable of making working skills that can be used later.


#MCP SERVER
    - MCP servers can be easily added directly by using the config.json file.
    - Only github MCP server is added, which offers 44 tools.
    - All the avaiable mcp servers and their number of tools available can be viewed by using command '/mcp list' in the chat directly.

    WORKFLOW:
        - Loads MCP server from config.json using load_mcp_config which reads the file and substitutes the environment variables placeholders.
        - Then MCPManager.connect_all() creates a session for each server.
        - After the session is initialized, it calls list_tools() to discover all the tools available on the server.
        - Each discovered tool is added to a list called openai_tools with the same tool schema as of the local tools.
        - These openai tools are later added to TOOLS in the agent loop, therefore the model receives local + server tools.
        - If the model calls a mcp tool, it is done using call_tool(), it then receives the response, converts it to json format and returns to model in a normal tool result.

    Adding a new MCP server only requires adding the the server info in config.json, no need to change the python code or the logic.


#Cool features:
    - Skill that creates a skill: This is just a new skill(no hardcoded python code or logic change, just a .md file), that gives the model instructions on how to make a new skill, the format it should use(it tells the model to read a skill.md and use that same format), where to make this file, and what not to do.
        e.g/test: the skill 'debug_python' is purely made by the model using the simple prompt "make a new skill which reviews python code, debugs it   and suggests improvements".
    
    - '/mcp list': This is a simple command which gives user information about all the connected mcp servers, their name and number of tools offered, it was done by making a dict(connected_server), which for each server in MCPManager.connect_all(), saves the name and len(tools.tools), it then if called simply provides it's content.

    



LIMITATIONS:
    -  The model sometimes gets confused and uses same tool repeatedly until hits iteration limit.
    - The model sometimes uses github tools for a local task, even though after many attempts to refine the system prompt and tools, skills description, this problem remains.
    - The model uses a lot lot of tokens now(I ran out of credits).



#IDEAS
    1) better system prompt.
    2) Can give the project a tui.
    3) Add voice commands.


##MODEL:
    "claude-sonnet-5-5" (Anthropic API, via its OpenAI-compatible endpoint)