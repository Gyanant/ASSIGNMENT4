description = [[
Fast HTTP info script: status, server, title
]]

author = "Your Name"
license = "Same as Nmap"
categories = {"safe"}

portrule = function(host, port)
  return port.number == 80 or port.number == 8080
end

action = function(host, port)
  local http = require "http"

  -- Fast request (no heavy options)
  local response = http.get(host, port, "/")

  if not response then
    return "No response"
  end

  local server = response.header["server"] or "Unknown"
  local status = response.status or "Unknown"

  local title = "N/A"
  if response.body then
    title = response.body:match("<title>(.-)</title>") or "No title"
  end

  return "Status: " .. status ..
         "\nServer: " .. server ..
         "\nTitle: " .. title
end