try:
  while True:
    # read in a packet
    raw_buffer = sniffer.recvfrom(65565)[0]
    # create an IP header from the first 20 bytes of the buffer
    ip_header = IP(raw_buffer[0:20])
    
    # print out the protocol that was detected and the hosts
    print "Protocol: %s %s -> %s" % (ip_header.protocol, ip_header.src_¬
    address, ip_header.dst_address)
    # handle CTRL-C

except KeyboardInterrupt:
  # if we're using Windows, turn off promiscuous mode
  if os.name == "nt":
  sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_OFF)
