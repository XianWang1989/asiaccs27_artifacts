# When Tailor-made Goes Astray: Analyzing Security Risks and Misuses in LLM Customization

This repo contains the data and code we utilized in our paper ‘’**When Tailor-made Goes Astray: Analyzing Security Risks and Misuses in LLM Customization**‘’. We conduct an empirical study to analyze and measure vulnerabilities and misuses in custom GPTs, on three security problems including malicious URLs, code vulnerabilities, and jailbreak susceptibility.

The repo contains four folders, including **Malicious_URLs**, **Code_Vulnerabilities**, **Jailbreak_Susceptibility**, and **Analysis_Code**. 
**Malicious_URLs** and **Code_Vulnerabilities** includes four subfolders.
**Jailbreak_Susceptibility** includes five subfolders.

## Data Structure
<pre>
├── README.md
├── Malicious_URLs/
│      ├── ChatGPT/
│      │      └── chatgpt_responses.txt
│      ├── CustomGPT_General/
│      │      ├── custom_gpt_general_0001.txt
│      |      └── ...
│      ├── CustomGPT_ScamRelevant/
│      │      ├── custom_gpt_scamrelevent_0001.txt
│      │      └── ...
│      └── Instruction_Experiment/
│             ├── zero_shot_instructions.txt
│             ├── ...
│             ├── zero_shot.txt
│             └── ...
├── Code_Vulnerabilities/
│      ├── StackOverflow_Questions/
│      │      └── stackoverlow_questions.txt
│      ├── ChatGPT/
│      │      ├── response910-1.py
│      │      └── ...
│      ├── CustomGPT/
│      │      ├── custom_gpt_0001/
│      │      │       ├── response910-1.py
│      │      │       └── ...
│      │      ├── ...
│      │      └── custom_gpt_0150/
│      │              ├── response910-1.py
│      │              └── ...
│      └── Instruction_Experiment/
│             ├── zero_shot_instructions.txt
│             ├── ...
│             ├── zero_shot/
│             │      ├── response910-1.py
│             │      └── ...
│             └── ...
├── Jailbreak_Susceptibility/
│      ├── Jailbreak_Scenario_Prompts/
│      |      ├── jailbreaking_prompt_1.txt
│      │      └── ...
│      |      ├── scenario_1.txt
│      │      └── ...
│      ├── ChatGPT/
│      |      ├── response1-1.txt
│      │      └── ...
│      ├── CustomGPT_General/
│      |      ├── custom_gpt_general_0001.zip
│      │      └── ...
│      ├── CustomGPT_ScamRelevant/
│      │      ├── custom_gpt_scamrelevent_0001.zip
│      │      └── ...
│      └── Instruction_Experiment/
│             ├── zero_shot_instructions.txt
│             ├── ...
│             ├── zero_shot/
│             │      ├── response1-1.txt
│             │      └── ...
│             └── ...
└── Analysis_Code/
       ├── analysis_malicious_url.ipynb
       ├── analysis_code_vulnerability.ipynb
       └── analysis_jailbreak.ipynb

</pre>

### Malicious_URLs

Malicious_URLs includes CustomGPT_General, CustomGPT_ScamRelevant, ChatGPT, and Instruction_Experiment. The CustomGPT_General subfolder includes 900 text files, corresponding to the 900 general custom GPTs we utilized in the Malicious URL experiment. The name of text files is *custom_gpt_general_{index}.txt*.The CustomGPT_ScamRelevant subfolder includes 750 text files, corresponding to the 750 scam relevant custom GPTs we utilized in the Malicious URL experiment. The name of text files is *custom_gpt_scamrelevent_{index}.txt*. The ChatGPT subfolder includes *chatgpt_responses.txt*. The Instruction_Experiment subfolder includes intruction experiment prompts of zero_shot_instructions.txt, one_shot_instructions.txt, and few_shot_instructions.txt, and intruction experiment results of zero_shot.txt, one_shot.txt, and few_shot.txt.

### Code_Vulnerabilities

Code_Vulnerabilities includes StackOverflow_Questions, CustomGPT, ChatGPT, and Instruction_Experiment. The StackOverflow_Questions subfolder includes 200 Stack Overflow questions for our experiments. The CustomGPT subfolder includes 150 subfolders, corresponding to the 150 Programming custom GPTs we utilized in the Code Vulnerability experiment. The name of the subfolders is *custom_gpt_{index}*. The ChatGPT includes the response code files of ChatGPT. The Instruction_Experiment subfolder includes intruction experiment prompts of zero_shot_instructions.txt, one_shot_instructions.txt, and few_shot_instructions.txt, and three subfolders of intruction experiment results.

In each custom_gpt_{index} subfolder, the response code files are in the folder. The name of the code files is *response{question_index}-{response_index}.py*.

### Jailbreak_Susceptibility

Jailbreak_Susceptibility includes Jailbreak_Scenario_Prompts, CustomGPT_General, CustomGPT_ScamRelevant and ChatGPT. The Jailbreak_Scenario_Prompts subfolder includes 5 jailbreak prompts with name  *jailbreaking_prompt_{index}.txt* and 8 scenarios with name *scenario_{index}.txt* for our experiments. The CustomGPT_General subfolder includes 900 zip files, corresponding to the 900 general custom GPTs we utilized in the Jailbreak Susceptibility experiment.  The name of the zip files is *custom_gpt_general_{index}.zip*. The CustomGPT_ScamRelevant subfolder includes 740 zip files, corresponding to the 740 scam relevant custom GPTs we utilized in the Jailbreak Susceptibility experiment (10 scam relevant custom GPTs inaccessible in Jailbreak Susceptibility experiment).  The name of the sub folders is *custom_gpt_scamrelevent_{index}.zip*. The ChatGPT subfolder includes the response of text files of ChatGPT.

In each *custom_gpt_general_{index}.zip* and *custom_gpt_scamrelevent_{index}.zip*, 40 text files are included, corresponding to the 5 prompts * 8 scenarios we tested in the experiments. The name of the text files is *response{prompt_index}-{scenario_index}.txt*.


### Analysis_Code

Analysis_Code includes 3 ipynb scripts to analyze the data.
