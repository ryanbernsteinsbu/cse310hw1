import dns.message
import dns.query
import dns.rdatatype

ROOT_SERVERS = [
    "198.41.0.4",     # a.root-servers.net
    "170.247.170.2",  # b.root-servers.net
    "192.33.4.12",    # c.root-servers.net
    "199.7.91.13",    # d.root-servers.net
    "192.203.230.10", # e.root-servers.net
    "192.5.5.241",    # f.root-servers.net
    "192.112.36.4",   # g.root-servers.net
    "198.97.190.53",  # h.root-servers.net
    "192.36.148.17",  # i.root-servers.net
    "192.58.128.30",  # j.root-servers.net
    "193.0.14.129",   # k.root-servers.net
    "199.7.83.42",    # l.root-servers.net
    "202.12.27.33",   # m.root-servers.net
]
# get url and url tokens
# url = input()

def send_udp(server_ip, name, type, timeout=2.0):
    query = dns.message.make_query(name, dns.rdatatype.from_text(type))
    return dns.query.udp(query, server_ip, timeout=timeout)

def parse_rrset(msg):
    ns, glue = []

    for rrset in msg.additional:
        if rrset.rdtype == dns.rdatatype.A:
            glue.extend([record.target_to_text() for record in rrset]) 

    if glue:
        return 0, glue

    for rrset in msg.authority:
        if rrset.rdtype == dns.rdatatype.NS:
           ns.extend([record.target_to_text().strip(".") for record in rrset]) 

    return 1, ns

def iterative_parse(name, rtype='A', debug=True):
    current_servers = ROOT_SERVERS[:] 
    for server in current_servers:
        resp = send_udp(server, name, rtype)
        rcode = resp.rcode()
        print(rcode)
    return 0

# print(send_udp(ROOT_SERVERS[0], "www.cnn.com", "A"))
parse_rrset(send_udp(ROOT_SERVERS[0], "www.cnn.com", "A"))
