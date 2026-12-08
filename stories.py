"""
Story data only. No game logic lives here. Everything is stored in LISTS.

HOW THE DATA IS LAID OUT
  choice = [text, feedback]
  stage  = [scenario, choices, hint]      <- choices is a list of 3 choices
  story  = [title, intro, stages, explanation]
           (intro is a stage with "" as its hint, stages is a list of 3 stages)

  STORIES = [story1, story2, story3]

IMPORTANT: the CORRECT choice is ALWAYS FIRST in each list of choices.
The game shuffles the choices before showing them, so the order here
never reaches the player.
"""


####  Senario 1 #####

story1 = [
    'Home Invasion',  # title
    # intro (a stage with no hint)
    [
        ("It's Sunday morning when you get a call from your grandfather "
         "complaining that his computer is so slow that he can't do "
         'anything, not even open the calculator. You pack your things '
         'and head over to diagnose the problem. When you get to his '
         'house, you ask him if he installed any new apps recently and '
         'he tells you no. He does however say that his buddy had the '
         'same problem, and sent him a link to a free antivirus. What do'
         ' you ask him?'),  # scenario
        [  # choices (correct one first)
            [
                '"Let me take a look at Task Manager real quick."',  # text
                'You pull up the process list.',  # feedback
            ],
            [
                '"Grandpa, what did you click?" (interrogate him first)',  # text
                ("He panics, goes quiet, and says he doesn't remember. You've "
                 'lost your chance to check his browser history and you lose the'
                 " 'source' clue."),  # feedback
            ],
            [
                '"Just hold on, let me Google \'slow computer fix.\'"',  # text
                ("You spend 10 minutes reading forum posts about 'clearing "
                 "cache' and 'defragmenting.' Grandpa's computer gets slower "
                 'while you read.'),  # feedback
            ],
        ],
        '',  # hint
    ],
    [  #### the 3 stages ###
        [
            ("Since grandpa's computer is slow, you pull up the task manager"
             ' and notice the antivirus and other bloatware consuming large '
             'amounts of CPU (Central Processing Unit) power. What do you do'
             ' next?'),  # scenario
            [  # choices (correct one first)
                [
                    ('Identify the suspicious process (e.g., "SystemOptimizer.exe" '
                     'at 92% CPU)'),  # text
                    "You spot the process that doesn't belong.",  # feedback
                ],
                [
                    'Blame the antivirus for being "too aggressive"',  # text
                    ("Grandpa gets frustrated, and tells you he'll figure it out "
                     'himself.'),  # feedback
                ],
                [
                    ('Tell him the computer is just "old" and suggest buying a new '
                     'one.'),  # text
                    ('Grandpa is offended and tells you to go away as he tries to '
                     'fix it. The process is still running.'),  # feedback
                ],
            ],
            ("Diagnosis: What's actually using all the resources? Not every "
             'process is a threat. Which one looks off?'),  # hint
        ],
        [
            ("You've spotted the process that was taking up all the RAM "
             '(Random Access Memory) and CPU. What do you do next?'),  # scenario
            [  # choices (correct one first)
                [
                    'End the task (right-click -> End Process Tree)',  # text
                    'The CPU/RAM drops immediately.',  # feedback
                ],
                [
                    'Restart the computer.',  # text
                    ("It reboots, the process auto-starts again and you're back to "
                     'square one.'),  # feedback
                ],
                [
                    'Close all other programs to "free up RAM"',  # text
                    ("This doesn't fix anything. The suspicious executable is still "
                     'running.'),  # feedback
                ],
            ],
            ('Containment: You can stop it right now. But will it come back?'
             " Killing the process isn't the same as removing it."),  # hint
        ],
        [
            ("The process is dead, but you know it'll come back. How do you "
             'remove the persistence?'),  # scenario
            [  # choices (correct one first)
                [
                    ('Check the startup -> find the entry -> delete it -> run a '
                     'quick scan'),  # text
                    "Grandpa's PC is clean!",  # feedback
                ],
                [
                    'Just delete the .exe file from Downloads.',  # text
                    ('The startup entry still fires and the process respawns in 2 '
                     'minutes.'),  # feedback
                ],
                [
                    'Factory reset the whole computer.',  # text
                    'That was overkill and grandpa loses all his photos.',  # feedback
                ],
            ],
            ("Cleanup: It's set to run every time the PC starts. Where? One "
             "fix isn't enough. Check for a second way it restarts."),  # hint
        ],
    ],
    ('SCENARIO REVIEW: HOME INVASION\n'
     '\n'
     'What happened: Your grandfather\'s friend sent him a link to a '
     '"free antivirus." It was really rogue security software (also '
     'called scareware), which is a type of Trojan. A Trojan is malware '
     'disguised as a useful program. Grandpa installed it himself, '
     'thinking it would protect him.\n'
     '\n'
     'How it worked:\n'
     '- Disguise: It looked like a legitimate antivirus, so Grandpa '
     'trusted it. This is social engineering: tricking the person '
     'instead of hacking the computer.\n'
     '- Resource drain: "SystemOptimizer.exe" used 92% of the CPU and '
     'most of the RAM, which is why even the calculator would not open.\n'
     '- Persistence: It added itself to the startup list so it would '
     'relaunch every time the PC turned on. That is why restarting or '
     'deleting the .exe alone did not work.\n'
     '\n'
     'What you did right:\n'
     '1. Diagnosed by checking Task Manager for the process using the '
     'most resources.\n'
     '2. Contained it by ending the process tree.\n'
     '3. Removed persistence by deleting the startup entry and running '
     'a scan, without overreacting with a factory reset.\n'
     '\n'
     'How to prevent it:\n'
     '- Only download software from official sources, and never from a '
     'link a friend sends.\n'
     '- Remember that real antivirus programs do not need to be '
     '"found" through a random link.\n'
     '- Ask someone you trust before installing anything new.'),  # explanation 
]

####  Senario 2 #####

story2 = [
    'Workplace Illness',  # title
    # intro (a stage with no hint)
    [
        ("You're about to clock in for your 9:00 AM shift, when you get "
         'bombarded with Slack messages from three (3) associates in the'
         ' finance department detailing that their files are corrupted, '
         'slow to open, or missing. How do you respond?'),  # scenario
        [  # choices (correct one first)
            [
                ('"Is everyone who\'s seeing this the one who opened the budget '
                 'file from the shared drive?"'),  # text
                'You immediately narrow the scope. Three people, one file.',  # feedback
            ],
            [
                ('"Everyone, please reboot your machines and let me know if that'
                 ' helps."'),  # text
                ('Four people reboot. The malware re-executes from the shared '
                 'file on next open. Now six people are reporting issues. 3 more'
                 ' people have been infected.'),  # feedback
            ],
            [
                '"I\'ll open a ticket with the IT vendor, they\'ll handle it."',  # text
                ("The ticket says 'estimated response: 4-6 hours.' The malware "
                 'is still spreading. By the time anyone looks at it, the server'
                 ' is hit.'),  # feedback
            ],
        ],
        '',  # hint
    ],
    [  # the 3 stages
        [
            ('You now know that three people have opened the corrupted file.'
             ' What do you do next?'),  # scenario
            [  # choices (correct one first)
                [
                    ('Check multiple machines and look for a common pattern (same '
                     'file recently opened, same shared folder accessed)'),  # text
                    "You identify it's not isolated, it's actually spreading!",  # feedback
                ],
                [
                    ("Fix just the first coworker's machine (clear temp files, "
                     'restart)'),  # text
                    ('That one machine is fine, but the other two are now worse. The'
                     ' malware is still active!'),  # feedback
                ],
                [
                    ("Assume it's a Windows update glitch and tell everyone to "
                     'reboot.'),  # text
                    ('All machines reboot, and the malware re-executes from the '
                     'shared file. Now five coworkers are reporting issues.'),  # feedback
                ],
            ],
            ("Triage. What do all three machines have in common? It's not "
             'random. Find the shared thread.'),  # hint
        ],
        [
            ("You've discovered that the malware is spreading! After some "
             "quick research about the behavior of the malware, you've "
             'discovered that a worm has infected the machines (think work '
             'computers). What do you do next?'),  # scenario
            [  # choices (correct one first)
                [
                    ('Trace the infection path back to the original shared file '
                     '(check file access logs / recent shared documents)'),  # text
                    ('You find "Q4_Budget_Final.xlsm" in the shared drive with a '
                     'hidden macro (a small script embedded in an Office file '
                     'that runs automatically).'),  # feedback
                ],
                [
                    'Start deleting suspicious files on each machine one by one.',  # text
                    ("You're playing whack-a-mole. The worm re-copies itself from "
                     'the shared drive every time. You waste time and lose ground.'),  # feedback
                ],
                [
                    'Shut down the entire office network immediately.',  # text
                    ('Everyone is locked out, including the machines you need to '
                     "investigate. You've created a bigger problem."),  # feedback
                ],
            ],
            ('Source Hunt. Who opened it first? When? From where? The file '
             "didn't appear out of nowhere. Trace it backward."),  # hint
        ],
        [
            ("You've found the source file. The worm is still spreading to "
             'new machines every few minutes. How do you stop it?'),  # scenario
            [  # choices (correct one first)
                [
                    ('Isolate infected machines from the network -> delete the macro'
                     ' from the shared file -> verify no new infections.'),  # text
                    'Good work! The office is clean and the damage is contained!',  # feedback
                ],
                [
                    "Delete the shared file and hope that's enough.",  # text
                    ("The worm is already on the infected machines' local drives. It"
                     ' keeps running and re-copies itself.'),  # feedback
                ],
                [
                    ('Run a full antivirus scan on every machine before doing '
                     'anything else.'),  # text
                    ('The scan takes 45 min per machine. The worm infects the server'
                     ' in the meantime and the server is now compromised too.'),  # feedback
                ],
            ],
            ("Containment & Cleanup. Deleting the file won't kill what's "
             'already running. The worm has a local copy on every infected '
             "machine. Check the server. It's already there."),  # hint
        ],
    ],
    ('SCENARIO REVIEW: WORKPLACE ILLNESS\n'
     '\n'
     'What happened: A budget file on the shared drive, '
     '"Q4_Budget_Final.xlsm," had a hidden macro (a small script '
     'embedded in an Office file that runs automatically) containing a '
     'worm. A worm is malware that copies itself from machine to '
     'machine without anyone having to run it again.\n'
     '\n'
     'How it worked:\n'
     '- Entry point: An employee opened the shared file and enabled the '
     'macro, which started the infection.\n'
     '- Self-replication: Every time someone opened the file, the worm '
     'copied itself onto that machine and back to the shared drive. '
     'That is why three affected machines became five, then six, then '
     'the server.\n'
     '- Why rebooting failed: The worm re-executed from the shared file '
     'the next time anyone opened it, and it also kept a local copy on '
     'every infected machine.\n'
     '\n'
     'What you did right:\n'
     '1. Triaged by looking for what the affected machines had in '
     'common (the same file and shared folder).\n'
     '2. Traced the infection back to the source file using the access '
     'logs.\n'
     '3. Contained it by isolating the infected machines, removing the '
     'macro from the shared file, and verifying there were no new '
     'infections.\n'
     '\n'
     'How to prevent it:\n'
     '- Keep macros disabled by default, and only enable them for files '
     'you trust and expected.\n'
     '- Limit who can edit files on the shared drive.\n'
     '- Keep antivirus and backups current, and report strange files '
     'right away.'),  # explanation 
]

####  Senario 3 #####

story3 = [
    'All Systems Down',  # title
    # intro (a stage with no hint)
    [
        ("It's 2:14 AM. Your phone buzzes. The hospital's monitoring system "
         'just went silent. Every patient alarm, every Electronic Health '
         'Record, every lab result. You rush to the hospital and notice a '
         'car outside.\n\n'
         'You walk into the dark building with chills down your back. You '
         'run to the server room and see a singular piece of paper taped '
         'to the door: "You had one chance. - J.R." What do you do next?'),  # scenario
        [  # choices (correct one first)
            [
                'Analyze the note closer.',  # text
                ('You inspect the note more closely when you realize J.R. is '
                 'the name of the ex-admin who was terminated last month and '
                 "their badge should've been deactivated. You pull up the "
                 'access logs on your phone (still has LTE). The badge was not '
                 'deactivated. You know exactly who did this and how they got '
                 'in.'),  # feedback
            ],
            [
                'Call 911 first.',  # text
                ('Police: "Is there an active threat inside the building?" You: '
                 '"No, the person is gone." "OK, we\'ll dispatch a unit in 20 '
                 'minutes." You\'re now waiting on police for a cyber incident '
                 'while the UPS is draining.'),  # feedback
            ],
            [
                "Try to call the hospital's main line to see if anyone is inside.",  # text
                ('The phone system is dead. It runs on the same network. You '
                 'waste 10 minutes trying every extension. Meanwhile, the UPS '
                 '(Uninterruptible Power Supply, a battery backup device that '
                 'provides emergency power to servers and network equipment '
                 'during electrical outages) on the domain controller drops '
                 'below 60%.'),  # feedback
            ],
        ],
        '',  # hint
    ],
    [  # the 3 stages
        [
            ("The server room door is propped open with a fire extinguisher, "
             "so J.R. clearly knew you'd come. Inside, the domain controller's "
             'fans are screaming. The UPS display reads 71% and falling. Racks '
             'are dark, the network switches are dead, and the building\'s '
             'power panel behind you shows tripped breakers. Something is '
             'wrong in a very deliberate way. What do you do first?'),  # scenario
            [  # choices (correct one first)
                [
                    "Check the domain controller's console and event logs",  # text
                    ('You log in at the console. The event log shows a Group '
                     'Policy Object created at 1:52 AM from J.R.\'s account. It '
                     'pushes an unknown executable to every machine that connects '
                     'to the domain. Files on the file server are being '
                     'overwritten with random data, and there is no ransom note, '
                     'no payment demand, and no encryption key. At 1:58 AM '
                     'someone shut down the building management system (BMS) '
                     "breakers, cutting power to the server room and the network "
                     "closet. You've confirmed this is a wiper, malware designed "
                     'to destroy data permanently, not hold it for ransom.'),  # feedback
                ],
                [
                    'Reboot the domain controller to "clear" whatever is running',  # text
                    ('You hit the power button. The DC shuts down and starts back '
                     'up, but the wiper is set to run at startup, and it hits the '
                     'boot sector before Windows even loads. The UPS drops '
                     'another 15% during the restart.'),  # feedback
                ],
                [
                    'Look for a ransom note and try to contact J.R. to negotiate',  # text
                    ('You search every screen and the printer queue. There is no '
                     "ransom note and no Bitcoin address, because J.R. isn't "
                     'asking for anything. Your email to J.R. bounces. You spend '
                     '20 minutes searching while the wiper keeps overwriting the '
                     'file server.'),  # feedback
                ],
            ],
            ("Diagnosis: Before you can fix anything, you need to know what "
             "you're dealing with. Look for evidence, don't guess."),  # hint
        ],
        [
            ("Physical Recovery: You know what's down. Power is tripped at the "
             'BMS, the server room is on UPS (dying), and the network is dead. '
             'Restore it, but order matters.'),  # scenario
            [  # choices (correct one first)
                [
                    ('Restore in sequence: BMS power -> server room -> network '
                     'closet -> floor access points'),  # text
                    ('Each layer comes up cleanly. The domain controller is '
                     'stable. You can now investigate digitally.'),  # feedback
                ],
                [
                    'Restore all power at once (flip the main breaker)',  # text
                    ('Machines that were mid-write during the shutdown get file '
                     'system corruption. You now have both wiper damage and '
                     'corrupted disks on 40+ workstations. Time penalty: -2 '
                     'hours.'),  # feedback
                ],
                [
                    'Bring the network up before the server room',  # text
                    ('Workstations come online and immediately try to '
                     'authenticate against the domain controller, which is still '
                     'running the wiper via GPO. The wiper jumps to every machine '
                     "that connects. You've just spread it to the whole floor. "
                     'Time penalty: -3 hours.'),  # feedback
                ],
            ],
            ('Recovery Order: Think about what depends on what. Power first, '
             'then the servers, then everything that connects to them.'),  # hint
        ],
        [
            ('Wiper Containment: Power and network are back. The domain '
             'controller is still alive on UPS and the wiper is still '
             "propagating via Group Policy. You can see it's already "
             'overwritten 60% of the file server. You have ~4 hours left '
             'before the UPS dies and the DC goes dark for good.'),  # scenario
            [  # choices (correct one first)
                [
                    ('Isolate the DC from the network -> kill the wiper process '
                     'on the DC -> disable the malicious GPO -> quarantine '
                     'already-wiped machines -> begin restore from offsite '
                     'backup'),  # text
                    ('The wiper is stopped. You save ~40% of the data. Offsite '
                     'backup restores the rest.'),  # feedback
                ],
                [
                    'Restore from the local backup server first',  # text
                    ('The local backup server is on the same network as the DC. '
                     "The wiper already hit it. You're restoring from a wiped "
                     'source. Time penalty: -2 hours.'),  # feedback
                ],
                [
                    'Bring all remaining machines online to "assess what\'s left"',  # text
                    ('Every machine that connects re-pulls the malicious GPO. The '
                     'wiper completes on the remaining 40% of the file server. '
                     'Total data loss on the primary. You can only restore from '
                     'offsite (slower, incomplete). Time penalty: -3 hours. '
                     'A patient in surgery loses access to their allergy '
                     'records.'),  # feedback
                ],
            ],
            ('Containment: Stop the spread before you restore anything. Where '
             'is the wiper coming from, and which backup can it not '
             'reach?'),  # hint
        ],
    ],
    ('SCENARIO REVIEW: HOSPITAL BLACKOUT\n'
     '\n'
     'What happened: J.R., a terminated admin whose badge was never '
     'deactivated, walked into the hospital at night. He shut down power '
     'at the building management system (BMS) and pushed a malicious '
     'Group Policy Object (GPO) from the domain controller. The GPO '
     'spread a wiper, which is malware designed to permanently destroy '
     'data. Unlike ransomware, a wiper does not ask for payment or offer '
     'a way to get your files back.\n'
     '\n'
     'How it worked:\n'
     '- Insider threat: The attacker was a former employee who still had '
     'access. Nobody had to hack in, because the old credentials and '
     'badge still worked.\n'
     '- Abuse of Group Policy: The domain controller manages every '
     'machine on the network. By planting a malicious GPO there, the '
     'wiper automatically ran on every workstation that connected.\n'
     '- Sabotage of recovery: Cutting power and the network was part of '
     'the attack. It left you with a dying UPS, no phones, and no way to '
     'coordinate the response.\n'
     '- Reaching the backups: The local backup server was on the same '
     'network, so the wiper hit it too. Only the offsite backup was '
     'safe.\n'
     '\n'
     'What you did right:\n'
     '1. Assessed by checking the DC\'s console and event logs, and '
     'identified a wiper instead of ransomware.\n'
     '2. Restored in order: BMS power, then the server room, then the '
     'network closet, then the floor access points.\n'
     '3. Contained by isolating the DC, killing the wiper process, '
     'disabling the malicious GPO, and quarantining wiped machines.\n'
     '4. Recovered from the offsite backup, which was unreachable by the '
     'wiper.\n'
     '\n'
     'How to prevent it:\n'
     '- Deactivate badges and accounts the moment someone is '
     'terminated.\n'
     '- Monitor and alert on new or changed Group Policy Objects.\n'
     '- Keep at least one backup offsite or offline, separate from the '
     'main network (the "3-2-1" rule: 3 copies, 2 types of media, 1 '
     'offsite).\n'
     '- Limit who has domain admin privileges, and review access logs '
     'regularly.\n'
     '- Have a written incident response plan, including a backup way to '
     'communicate if phones and network go down.\n'
     '\n'
     'Key takeaway: Ransomware and wipers can look similar at first, but '
     'the response is different. With a wiper there is no payment that '
     'fixes it, so the priorities are containment and clean backups.'),  # explanation
]

# The list the game reads from. Story 1 is STORIES[0], story 2 is STORIES[1], ...
STORIES = [story1, story2, story3]
