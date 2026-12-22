# C10 — THE WARDEN

**The job:** an access auditor that answers, for any person, every way they can still get into a workspace.

**You will learn to**
- **ICM:** trace every route to a result, not just the first one.
- **EdubaWare:** read **Role** and **Because**, and check what a team opens before adding anyone to it.

**Learn first:** [People, teams & access](https://www.skool.com/cliefnotes/classroom/707392a6?md=087149ec0f54426aa0dc7a6956cc5a12)

**The idea.** You remove a client from a team and they can still open the project. Nothing is broken: they had a second way in. Finding one route feels like an answer, which is why people stop looking. The Warden's job is to keep going until every route is listed.

**The challenge**
1. Write down an access list for an organisation: people, teams, workspaces, organisation-wide access and pending invitations. Base it on yours and change the names.
2. Have a script work out every route from each person to each workspace.
3. For each route, show the role and the reason, as **Because** does.
4. Show what would change if one route were removed, and what would not.
5. Look up yourself under **Manage → People** in your own organisation. Create an empty team, see what **Where it is** would open to a future member, and check that the Warden agrees.
6. Show the routes only. Do not recommend who should have access.

**Your practice**
- **Imports:** `kit/compute/`.
- **Adds:** `kit/routes/` (every route from an access list).
- **Used again in:** C12, C14, C16.

**Check yourself**
- Pick a person with two routes and remove one. Does the Warden still show the other?
- Does its answer match what EdubaWare shows for your own account?
- Can you explain a route to someone who has never seen the admin screen?

**How it's judged:** judges supply an access list of their own and ask about six people, including one who has been removed from a team.

**What carries the weight:** every route is found (40); each route is explained (25); it matches the platform (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a missed route for any person asked about.

**Submit:** your access list with invented names, route maps for four people on it, and the comparison with your own organisation.

**Stretch:** have the Warden compare two dates and report who gained or lost a route.
