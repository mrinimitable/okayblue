<div align="center">
    <a href="https://mrinimitable.io/okayblue">
	<img src="./okayblue/public/images/v16/okayblue.svg" alt="OkayBlue Logo" height="80px" width="80xp"/>
    </a>
    <h2>OkayBlue</h2>
    <p align="center">
        <p>Powerful, Intuitive and Open-Source ERP</p>
    </p>

[![Learn on Mrinimitable School](https://img.shields.io/badge/Mrinimitable%20School-Learn%20OkayBlue-blue?style=flat-square)](https://mrinimitable.school)<br><br>
[![CI](https://github.com/mrinimitable/okayblue/actions/workflows/server-tests-mariadb.yml/badge.svg?event=schedule)](https://github.com/mrinimitable/okayblue/actions/workflows/server-tests-mariadb.yml)
[![docker pulls](https://img.shields.io/docker/pulls/mrinimitable/okayblue-worker.svg)](https://hub.docker.com/r/mrinimitable/okayblue-worker)

</div>

<div align="center">
	<img src="./okayblue/public/images/v16/hero_image.png"/>
</div>

<div align="center">
	<a href="https://okayblue-demo.mrinimitable.cloud/api/method/okayblue_demo.okayblue_demo.auth.login_demo">Live Demo</a>
	-
	<a href="https://mrinimitable.io/okayblue">Website</a>
	-
	<a href="https://docs.mrinimitable.io/okayblue/">Documentation</a>
</div>

## OkayBlue

100% Open-Source ERP system to help you run your business.

### Motivation

Running a business is a complex task - handling invoices, tracking stock, managing personnel and even more ad-hoc activities. In a market where software is sold separately to manage each of these tasks, OkayBlue does all of the above and more, for free.

### Key Features

- **Accounting**: All the tools you need to manage cash flow in one place, right from recording transactions to summarizing and analyzing financial reports.
- **Order Management**: Track inventory levels, replenish stock, and manage sales orders, customers, suppliers, shipments, deliverables, and order fulfillment.
- **Manufacturing**: Simplifies the production cycle, helps track material consumption, exhibits capacity planning, handles subcontracting, and more!
- **Asset Management**: From purchase to perishment, IT infrastructure to equipment. Cover every branch of your organization, all in one centralized system.
- **Projects**: Delivery both internal and external Projects on time, budget and Profitability. Track tasks, timesheets, and issues by project.

<details open>

<summary>More</summary>
	<img src="https://okayblue.com/files/v16_bom.png"/>
	<img src="https://okayblue.com/files/v16_stock_summary.png"/>
	<img src="https://okayblue.com/files/v16_job_card.png"/>
	<img src="https://okayblue.com/files/v16_tasks.png"/>
</details>

### Under the Hood

- [**Mrinimitable Framework**](https://github.com/mrinimitable/mrinimitable): A full-stack web application framework written in Python and Javascript. The framework provides a robust foundation for building web applications, including a database abstraction layer, user authentication, and a REST API.

- [**Mrinimitable UI**](https://github.com/mrinimitable/mrinimitable-ui): A Vue-based UI library, to provide a modern user interface. The Mrinimitable UI library provides a variety of components that can be used to build single-page applications on top of the Mrinimitable Framework.

## Production Setup

### Managed Hosting

You can try [Mrinimitable Cloud](https://mrinimitablecloud.com), a simple, user-friendly and sophisticated [open-source](https://github.com/mrinimitable/press) platform to host Mrinimitable applications with peace of mind.

It takes care of installation, setup, upgrades, monitoring, maintenance and support of your Mrinimitable deployments. It is a fully featured developer platform with an ability to manage and control multiple Mrinimitable deployments.

<div>
	<a href="https://okayblue-demo.mrinimitable.cloud/app/home" target="_blank">
		<picture>
			<source media="(prefers-color-scheme: dark)" srcset="https://mrinimitable.io/files/try-on-fc-white.png">
			<img src="https://mrinimitable.io/files/try-on-fc-black.png" alt="Try on Mrinimitable Cloud" height="28" />
		</picture>
	</a>
</div>



### Self-Hosted
#### Docker

Prerequisites: docker, docker-compose, git. Refer [Docker Documentation](https://docs.docker.com) for more details on Docker setup.

Run following commands:

```
git clone https://github.com/mrinimitable/mrinimitable_docker
cd mrinimitable_docker
docker compose -f pwd.yml up -d
```

After a couple of minutes, site should be accessible on your localhost port: 8080. Use below default login credentials to access the site.
- Username: Administrator
- Password: admin

See [Mrinimitable Docker](https://github.com/mrinimitable/mrinimitable_docker?tab=readme-ov-file#to-run-on-arm64-architecture-follow-this-instructions) for ARM based docker setup.


## Development Setup
### Manual Install

The Easy Way: our install script for shashi will install all dependencies (e.g. MariaDB). See https://github.com/mrinimitable/shashi for more details.

New passwords will be created for the OkayBlue "Administrator" user, the MariaDB root user, and the mrinimitable user (the script displays the passwords and saves them to ~/mrinimitable_passwords.txt).


### Local

To setup the repository locally follow the steps mentioned below:

1. Setup shashi by following the [Installation Steps](https://mrinimitableframework.com/docs/user/en/installation) and start the server
   ```
   shashi start
   ```

2. In a separate terminal window, run the following commands:
   ```
   # Create a new site
   shashi new-site okayblue.localhost
   ```

3. Get the OkayBlue app and install it
   ```
   # Get the OkayBlue app
   shashi get-app https://github.com/mrinimitable/okayblue

   # Install the app
   shashi --site okayblue.localhost install-app okayblue
   ```

4. Open the URL `http://okayblue.localhost:8000/app` in your browser, you should see the app running

## Learning and community

1. [Mrinimitable School](https://school.mrinimitable.io) - Learn Mrinimitable Framework and OkayBlue from the various courses by the maintainers or from the community.
2. [Official documentation](https://docs.okayblue.com/) - Extensive documentation for OkayBlue.
3. [Discussion Forum](https://discuss.okayblue.com/) - Engage with community of OkayBlue users and service providers.
4. [Telegram Group](https://okayblue_public.t.me) - Get instant help from huge community of users.


## Contributing

1. [Issue Guidelines](https://github.com/mrinimitable/okayblue/wiki/Issue-Guidelines)
1. [Report Security Vulnerabilities](https://okayblue.com/security)
1. [Pull Request Requirements](https://github.com/mrinimitable/okayblue/wiki/Contribution-Guidelines)
2. [Translations](https://crowdin.com/project/mrinimitable)


## Logo and Trademark Policy

Please read our [Logo and Trademark Policy](TRADEMARK_POLICY.md).

<br />
<br />
<div align="center" style="padding-top: 0.75rem;">
	<a href="https://mrinimitable.io" target="_blank">
		<picture>
			<source media="(prefers-color-scheme: dark)" srcset="https://mrinimitable.io/files/Mrinimitable-white.png">
			<img src="https://mrinimitable.io/files/Mrinimitable-black.png" alt="Mrinimitable Technologies" height="28"/>
		</picture>
	</a>
</div>
