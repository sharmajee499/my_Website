---
title: ''
summary: ''
date: '2022-10-24'
type: landing
sections:
- block: resume-biography-3
  id: about
  content:
    username: me
    text: ''
    headings:
      about: Biography
      education: Education
      interests: Interests
  design:
    background:
      image:
        filename: background.jpg
        size: cover
        position: center
    name:
      size: md
    avatar:
      size: medium
      shape: circle
- block: features
  id: skills
  content:
    title: Skills
    items:
    - name: Kafka & streaming
      icon: brands/apachekafka
      description: ''
    - name: Oracle GoldenGate
      icon: brands/oracle
      description: ''
    - name: Python & SQL
      icon: brands/python
      description: ''
    - name: Azure
      icon: brands/microsoftazure
      description: ''
    - name: Terraform & CI/CD
      icon: brands/terraform
      description: ''
    - name: Observability
      icon: brands/grafana
      description: ''
    - name: Machine learning
      icon: hero/cpu-chip
      description: ''
    - name: Statistics
      icon: hero/chart-bar
      description: ''
  design:
    columns: 4
- block: resume-experience
  id: experience
  content:
    username: me
  design:
    date_format: January 2006
    is_education_first: false
- block: resume-awards
  id: accomplishments
  content:
    title: Accomplishments
    username: me
- block: collection
  id: posts
  content:
    title: Recent Posts
    count: 3
    filters:
      folders:
      - blog
    archive:
      enable: true
      text: See all posts
  design:
    view: article-grid
    columns: 3
- block: collection
  id: projects
  content:
    title: Projects
    count: 0
    filters:
      folders:
      - projects
  design:
    view: article-grid
    columns: 4
    fill_image: false
    show_date: false
    show_read_time: false
- block: collection
  id: publications
  content:
    title: Recent Publications
    count: 0
    filters:
      folders:
      - publications
  design:
    view: citation
- block: contact-info
  id: contact
  content:
    title: Contact
    connect_title: Connect
    email: sandeshsharma499@gmail.com
    social:
    - icon: brands/x
      url: https://twitter.com/sharmajee499
    - icon: brands/github
      url: https://github.com/sharmajee499
    - icon: brands/linkedin
      url: https://www.linkedin.com/in/sharmajee499/
    text: The best way to reach me is by email, or find me on the sites below.
---
